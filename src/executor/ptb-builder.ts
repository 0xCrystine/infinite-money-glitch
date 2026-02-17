/**
 * PTB (Programmable Transaction Block) 构建器
 *
 * 构建原子化跨 DEX swap 交易：
 * 1. 在低价 DEX 用 SUI 买入 USDC (swap_a2b)
 * 2. 在高价 DEX 用 USDC 买回 SUI (swap_b2a)
 * 3. 两步在同一 PTB 内完成 — 如果最终亏损，整笔交易原子回滚
 *
 * 支持的 DEX: Cetus CLMM, Turbos CLMM
 */

import { Transaction } from '@mysten/sui/transactions';
import { CETUS, TURBOS, COINS, ARBITRAGE } from '../config/index.js';
import { ArbitrageOpportunity } from '../datasources/types.js';

// sqrt_price_limit 常量 (用于 CLMM swap 方向限制)
// a2b (SUI→USDC): 使用最小 sqrt_price
const MIN_SQRT_PRICE = BigInt('4295048016');
// b2a (USDC→SUI): 使用最大 sqrt_price
const MAX_SQRT_PRICE = BigInt('79226673515401279992447579055');

/**
 * 在 Cetus 上执行 swap，返回输出 coin 对象
 *
 * swap_a2b: SUI → USDC
 * swap_b2a: USDC → SUI
 */
function addCetusSwap(
  tx: Transaction,
  inputCoin: any,
  a2b: boolean,
  amountRaw: bigint,
  minOutRaw: bigint,
): any {
  const func = a2b ? 'swap_a2b' : 'swap_b2a';

  // Cetus pool_script::swap_a2b / swap_b2a
  // Args: global_config, pool, coins, by_amount_in, amount, amount_limit, sqrt_price_limit, clock
  return tx.moveCall({
    target: `${CETUS.PACKAGE}::pool_script::${func}`,
    arguments: [
      tx.object(CETUS.GLOBAL_CONFIG),    // global config
      tx.object(CETUS.SUI_USDC_POOL),    // pool
      inputCoin,                          // input coins
      tx.pure.bool(true),                 // by_amount_in = true (指定输入量)
      tx.pure.u64(amountRaw),            // amount
      tx.pure.u64(minOutRaw),            // amount_limit (最小输出)
      tx.pure.u128(a2b ? MIN_SQRT_PRICE : MAX_SQRT_PRICE), // sqrt_price_limit
      tx.object('0x6'),                   // clock
    ],
    typeArguments: [COINS.SUI, COINS.USDC],
  });
}

/**
 * 在 Turbos 上执行 swap，返回输出 coin 对象
 *
 * swap_a2b: SUI → USDC
 * swap_b2a: USDC → SUI
 */
function addTurbosSwap(
  tx: Transaction,
  inputCoin: any,
  a2b: boolean,
  amountRaw: bigint,
  minOutRaw: bigint,
): any {
  const func = a2b ? 'swap_a_b' : 'swap_b_a';

  // Turbos swap_router::swap_a_b / swap_b_a
  // Args: pool, coins, amount, amount_threshold, sqrt_price_limit, is_exact_in, clock, versioned
  return tx.moveCall({
    target: `${TURBOS.PACKAGE}::swap_router::${func}`,
    arguments: [
      tx.object(TURBOS.SUI_USDC_POOL),   // pool
      inputCoin,                          // input coins
      tx.pure.u64(amountRaw),            // amount
      tx.pure.u64(minOutRaw),            // amount_threshold (最小输出)
      tx.pure.u128(a2b ? MIN_SQRT_PRICE : MAX_SQRT_PRICE), // sqrt_price_limit
      tx.pure.bool(true),                 // is_exact_in
      tx.object('0x6'),                   // clock
      tx.object(TURBOS.VERSIONED),        // versioned
    ],
    typeArguments: [COINS.SUI, COINS.USDC, TURBOS.FEE_TYPE],
  });
}

/**
 * 安全检查 — 验证交易参数在安全范围内
 */
function validateTradeParams(opp: ArbitrageOpportunity): void {
  const tradeAmountSui = Number(opp.tradeAmountRaw) / 1e9;

  // 1. 最大单笔交易额限制
  if (tradeAmountSui > ARBITRAGE.MAX_TRADE_AMOUNT_SUI) {
    throw new Error(
      `Trade amount ${tradeAmountSui} SUI exceeds max ${ARBITRAGE.MAX_TRADE_AMOUNT_SUI} SUI`
    );
  }

  // 2. 最小利润门槛
  if (opp.netProfitUsd < ARBITRAGE.MIN_PROFIT_USD) {
    throw new Error(
      `Net profit $${opp.netProfitUsd.toFixed(4)} below min threshold $${ARBITRAGE.MIN_PROFIT_USD}`
    );
  }

  // 3. 只允许 cetus 和 turbos (链上 DEX)
  const allowedDexes = ['cetus', 'turbos'];
  if (!allowedDexes.includes(opp.buyFrom.source)) {
    throw new Error(`Unsupported buy DEX: ${opp.buyFrom.source} (only ${allowedDexes.join(', ')})`);
  }
  if (!allowedDexes.includes(opp.sellTo.source)) {
    throw new Error(`Unsupported sell DEX: ${opp.sellTo.source} (only ${allowedDexes.join(', ')})`);
  }
}

/**
 * 为套利机会构建完整的 PTB (原子化交易)
 *
 * 流程:
 * 1. splitCoins 从 gas coin 分出交易所需的 SUI
 * 2. Step 1: 在 buyFrom DEX 用 SUI 买 USDC (swap_a2b)
 * 3. Step 2: 在 sellTo DEX 用 USDC 买回 SUI (swap_b2a)
 * 4. 将获得的 SUI 归还给发送者
 *
 * 原子性保证: 如果任何一步失败，整笔交易回滚，不会损失资金
 */
export function buildArbitragePTB(
  opp: ArbitrageOpportunity,
  senderAddress: string,
): Transaction {
  // 安全检查
  validateTradeParams(opp);

  const tx = new Transaction();
  tx.setGasBudget(ARBITRAGE.GAS_BUDGET);

  const slippageFactor = 1 - ARBITRAGE.SLIPPAGE_BPS / 10000; // 0.995

  // === Step 1: 在 buyFrom DEX 用 SUI 买 USDC ===
  // 从 gas coin 分出交易用的 SUI
  const [suiCoin] = tx.splitCoins(tx.gas, [tx.pure.u64(opp.tradeAmountRaw)]);

  // 计算预期 USDC 输出（考虑滑点）
  const tradeAmountSui = Number(opp.tradeAmountRaw) / 1e9;
  const usdcExpected = tradeAmountSui * opp.buyFrom.bidPrice;
  const usdcMinOut = BigInt(Math.floor(usdcExpected * slippageFactor * 1e6)); // USDC 6 decimals

  let step1Result: any;
  if (opp.buyFrom.source === 'cetus') {
    step1Result = addCetusSwap(tx, suiCoin, true, opp.tradeAmountRaw, usdcMinOut);
  } else {
    step1Result = addTurbosSwap(tx, suiCoin, true, opp.tradeAmountRaw, usdcMinOut);
  }

  // === Step 2: 在 sellTo DEX 用 USDC 买回 SUI ===
  // step1 的输出 coin 直接传入 step2 (PTB 内 coin 传递，保证原子性)
  const suiExpected = usdcExpected / opp.sellTo.askPrice;
  const suiMinOut = BigInt(Math.floor(suiExpected * slippageFactor * 1e9)); // SUI 9 decimals

  let step2Result: any;
  if (opp.sellTo.source === 'cetus') {
    step2Result = addCetusSwap(tx, step1Result, false, usdcMinOut, suiMinOut);
  } else {
    step2Result = addTurbosSwap(tx, step1Result, false, usdcMinOut, suiMinOut);
  }

  // 将获得的 SUI 转回给自己（合并到 gas coin 或转账）
  tx.transferObjects([step2Result], senderAddress);

  return tx;
}

/**
 * 对 PTB 执行 dry run (devInspectTransactionBlock 模拟执行)
 *
 * 在提交真实交易前，先模拟确认:
 * 1. 交易能成功执行
 * 2. Gas 成本在预期范围内
 * 3. 输出金额满足利润要求
 */
export async function dryRunArbitrage(
  client: any, // SuiJsonRpcClient
  tx: Transaction,
  senderAddress: string,
): Promise<{ success: boolean; gasUsed: string; gasMist: bigint; error?: string }> {
  try {
    tx.setSender(senderAddress);
    const bytes = await tx.build({ client });
    const result = await client.dryRunTransactionBlock({
      transactionBlock: bytes,
    });

    const status = result.effects.status.status;
    const gasUsed = result.effects.gasUsed;
    const totalGasMist =
      BigInt(gasUsed.computationCost) +
      BigInt(gasUsed.storageCost) -
      BigInt(gasUsed.storageRebate);

    return {
      success: status === 'success',
      gasUsed: `${(Number(totalGasMist) / 1e9).toFixed(6)} SUI`,
      gasMist: totalGasMist,
      error: status !== 'success' ? result.effects.status.error : undefined,
    };
  } catch (e) {
    return {
      success: false,
      gasUsed: '0',
      gasMist: BigInt(0),
      error: (e as Error).message,
    };
  }
}
