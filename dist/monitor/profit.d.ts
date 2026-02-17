/**
 * 利润计算与追踪
 */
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
export declare function generateProfitReport(opp: ArbitrageOpportunity): ProfitReport;
/**
 * 打印价格摘要 (支持多交易对)
 */
export declare function printPriceSummary(quotes: PriceQuote[]): void;
/**
 * 打印双腿套利机会
 */
export declare function printOpportunities(opps: ArbitrageOpportunity[]): void;
/**
 * 打印三角套利机会
 */
export declare function printTriangularOpportunities(opps: TriangularOpportunity[]): void;
