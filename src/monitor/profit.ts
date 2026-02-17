/**
 * 利润计算与追踪
 */

import { ARBITRAGE, DECIMALS, COINS, coinSymbol } from '../config/index.js';
import { ArbitrageOpportunity, PriceQuote, TriangularOpportunity } from '../datasources/types.js';

/** 利润报告 */
export interface ProfitReport {
  timestamp: string;
  buyDex: string;
  sellDex: string;
  buyPrice: string;
  sellPrice: string;
  spreadPct: string;
  tradeAmount: string;
  grossProfit: string;
  gasCost: string;
  slippageCost: string;
  netProfit: string;
  profitable: boolean;
}

/**
 * 为套利机会生成详细利润报告
 */
export function generateProfitReport(opp: ArbitrageOpportunity): ProfitReport {
  const tradeAmountSui = Number(opp.tradeAmountRaw) / 10 ** DECIMALS[COINS.SUI];
  const slippageCost = (ARBITRAGE.SLIPPAGE_BPS / 10000) * tradeAmountSui * opp.buyFrom.midPrice;

  return {
    timestamp: new Date(opp.timestamp).toISOString(),
    buyDex: `${opp.buyFrom.source} (${opp.buyFrom.poolId.slice(0, 10)}...)`,
    sellDex: `${opp.sellTo.source} (${opp.sellTo.poolId.slice(0, 10)}...)`,
    buyPrice: `$${opp.buyFrom.askPrice.toFixed(6)}`,
    sellPrice: `$${opp.sellTo.bidPrice.toFixed(6)}`,
    spreadPct: `${opp.spreadPct.toFixed(4)}%`,
    tradeAmount: `${tradeAmountSui} SUI`,
    grossProfit: `$${opp.grossProfitUsd.toFixed(6)}`,
    gasCost: `$${opp.gasCostUsd.toFixed(6)}`,
    slippageCost: `$${slippageCost.toFixed(6)}`,
    netProfit: `$${opp.netProfitUsd.toFixed(6)}`,
    profitable: opp.netProfitUsd > ARBITRAGE.MIN_PROFIT_USD,
  };
}

/**
 * 打印价格摘要 (支持多交易对)
 */
export function printPriceSummary(quotes: PriceQuote[]): void {
  console.log('\n📊 === Price Summary ===');
  console.log('─'.repeat(90));
  console.log(
    `${'Source'.padEnd(14)} ${'Pair'.padEnd(14)} ${'Bid'.padStart(12)} ${'Ask'.padStart(12)} ${'Mid'.padStart(12)} ${'Spread'.padStart(10)} ${'Fee'.padStart(8)}`,
  );
  console.log('─'.repeat(90));

  for (const q of quotes) {
    const spread = ((q.askPrice - q.bidPrice) / q.midPrice * 100).toFixed(3);
    const pair = `${coinSymbol(q.baseToken)}/${coinSymbol(q.quoteToken)}`;
    const fee = (q.feeRate * 100).toFixed(2) + '%';
    console.log(
      `${q.source.padEnd(14)} ${pair.padEnd(14)} ${('$' + q.bidPrice.toFixed(6)).padStart(12)} ${('$' + q.askPrice.toFixed(6)).padStart(12)} ${('$' + q.midPrice.toFixed(6)).padStart(12)} ${(spread + '%').padStart(10)} ${fee.padStart(8)}`,
    );
  }
  console.log('─'.repeat(90));
}

/**
 * 打印双腿套利机会
 */
export function printOpportunities(opps: ArbitrageOpportunity[]): void {
  if (opps.length === 0) {
    console.log('\n💤 No cross-DEX arbitrage opportunities found');
    return;
  }

  console.log(`\n🔍 === ${opps.length} Cross-DEX Arbitrage Opportunities ===`);

  for (const opp of opps.slice(0, 10)) { // 只显示 top 10
    const report = generateProfitReport(opp);
    const icon = report.profitable ? '✅' : '❌';

    console.log(`\n${icon} ${report.buyDex} → ${report.sellDex}`);
    console.log(`   Buy at ${report.buyPrice} | Sell at ${report.sellPrice} | Spread: ${report.spreadPct}`);
    console.log(`   Trade: ${report.tradeAmount} | Gross: ${report.grossProfit} | Gas: ${report.gasCost} | Net: ${report.netProfit}`);
  }
}

/**
 * 打印三角套利机会
 */
export function printTriangularOpportunities(opps: TriangularOpportunity[]): void {
  if (opps.length === 0) {
    console.log('\n💤 No triangular arbitrage opportunities found');
    return;
  }

  console.log(`\n🔺 === ${opps.length} Triangular Arbitrage Opportunities ===`);

  for (const opp of opps.slice(0, 10)) {
    const icon = opp.netProfitUsd > ARBITRAGE.MIN_PROFIT_USD ? '✅' : '📊';
    const dir = opp.direction === 'forward' ? '→' : '←';

    console.log(`\n${icon} ${opp.path} [${dir}]`);
    console.log(`   Product: ${opp.productDeviation.toFixed(6)} | Profit: ${opp.profitPct.toFixed(4)}% | Net: $${opp.netProfitUsd.toFixed(4)}`);

    for (const leg of opp.legs) {
      const pair = `${coinSymbol(leg.tokenIn)}→${coinSymbol(leg.tokenOut)}`;
      console.log(`   ${leg.source.padEnd(12)} ${pair.padEnd(16)} rate=${leg.effectiveRate.toFixed(6)} mid=${leg.midPrice.toFixed(6)} fee=${(leg.feeRate*100).toFixed(2)}%`);
    }
  }
}
