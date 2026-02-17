/**
 * Turbos Finance CLMM 价格数据源
 *
 * Turbos 是 Sui 上的 CLMM DEX，类似 Cetus。
 * 通过 RPC 直接查询池子对象获取 sqrt_price。
 */

import { SuiJsonRpcClient } from '@mysten/sui/jsonRpc';
import { COINS, DECIMALS } from '../config/index.js';
import { PriceQuote } from './types.js';

// Turbos SUI/USDC 池子地址 (0.25% fee tier, 主流量池)
const TURBOS_SUI_USDC_POOL = '0x5eb2dfcdd1b15d2021328258f6d5ec081e9a0cdcfa9e13a0eaeb9b5f7505ca78';

/** 从 sqrt_price (Q64.64 或 Q128 定点数) 转换为实际价格 */
function sqrtPriceX128ToPrice(sqrtPriceStr: string, decimalsA: number, decimalsB: number): number {
  // Turbos 使用与 Uniswap V3 类似的 sqrt_price 格式
  const sqrtPrice = Number(BigInt(sqrtPriceStr)) / 2 ** 64;
  const rawPrice = sqrtPrice * sqrtPrice;
  return rawPrice * 10 ** (decimalsA - decimalsB);
}

/**
 * 从 Turbos 池子获取 SUI/USDC 价格
 */
export async function getTurbosPrice(client: SuiJsonRpcClient): Promise<PriceQuote> {
  const obj = await client.getObject({
    id: TURBOS_SUI_USDC_POOL,
    options: { showContent: true },
  });

  if (!obj.data?.content || obj.data.content.dataType !== 'moveObject') {
    throw new Error(`Failed to fetch Turbos pool ${TURBOS_SUI_USDC_POOL}`);
  }

  const fields = obj.data.content.fields as any;

  // Turbos 池子字段: sqrt_price, fee_rate, liquidity 等
  const sqrtPriceStr = fields.sqrt_price || fields.current_sqrt_price;
  if (!sqrtPriceStr) {
    throw new Error('Turbos pool missing sqrt_price field');
  }

  // coin_a = SUI, coin_b = USDC → price = USDC per SUI
  const price = sqrtPriceX128ToPrice(String(sqrtPriceStr), DECIMALS[COINS.SUI], DECIMALS[COINS.USDC]);

  // Turbos 手续费率 (从池子读取或用默认值)
  const feeRate = Number(fields.fee || fields.fee_rate || 2500) / 1_000_000;
  const bidPrice = price * (1 - feeRate);
  const askPrice = price * (1 + feeRate);

  return {
    source: 'turbos',
    poolId: TURBOS_SUI_USDC_POOL,
    baseToken: COINS.SUI,
    quoteToken: COINS.USDC,
    bidPrice,
    askPrice,
    midPrice: price,
    feeRate,
    timestamp: Date.now(),
  };
}

/**
 * 获取所有 Turbos 价格
 */
export async function getAllTurbosPrices(client: SuiJsonRpcClient): Promise<PriceQuote[]> {
  try {
    return [await getTurbosPrice(client)];
  } catch (e) {
    console.warn(`[Turbos] Failed: ${(e as Error).message}`);
    return [];
  }
}
