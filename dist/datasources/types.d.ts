/**
 * 数据源类型定义
 */
/** 价格数据点 */
export interface PriceQuote {
    /** 数据源名称 (e.g. "cetus", "deepbook") */
    source: string;
    /** 池子地址 */
    poolId: string;
    /** base token type */
    baseToken: string;
    /** quote token type */
    quoteToken: string;
    /** 买入价 (用 quote 买 base 的价格, quote/base) */
    bidPrice: number;
    /** 卖出价 (卖 base 换 quote 的价格, quote/base) */
    askPrice: number;
    /** 中间价 */
    midPrice: number;
    /** fee rate (0-1) */
    feeRate: number;
    /** 时间戳 */
    timestamp: number;
}
/** 套利机会 (双腿，跨 DEX) */
export interface ArbitrageOpportunity {
    /** 买入来源 */
    buyFrom: PriceQuote;
    /** 卖出去向 */
    sellTo: PriceQuote;
    /** 价差 (%) */
    spreadPct: number;
    /** 交易量 (base token 原始单位) */
    tradeAmountRaw: bigint;
    /** 预估毛利润 (quote token 人类可读) */
    grossProfitUsd: number;
    /** 预估 gas 成本 (USD) */
    gasCostUsd: number;
    /** 预估净利润 (USD) */
    netProfitUsd: number;
    /** 时间戳 */
    timestamp: number;
}
/** 三角套利路径上的一步 */
export interface TriangularLeg {
    /** 数据源 */
    source: string;
    /** 池子地址 */
    poolId: string;
    /** 输入代币 */
    tokenIn: string;
    /** 输出代币 */
    tokenOut: string;
    /** 方向: a2b (base→quote) */
    a2b: boolean;
    /** 这一步的有效汇率 (扣除手续费后) */
    effectiveRate: number;
    /** 中间价 */
    midPrice: number;
    /** fee rate */
    feeRate: number;
}
/** 三角套利机会 */
export interface TriangularOpportunity {
    /** 路径上的每一步 */
    legs: TriangularLeg[];
    /** 路径描述 (e.g. "SUI → USDC → CETUS → SUI") */
    path: string;
    /** 乘积偏差 (>1 有利可图, e.g. 1.005 = 0.5% 利润) */
    productDeviation: number;
    /** 预估毛利润 (%) */
    profitPct: number;
    /** 预估净利润 (USD, 扣除 gas 和滑点) */
    netProfitUsd: number;
    /** 建议方向: 'forward' | 'reverse' */
    direction: 'forward' | 'reverse';
    /** 时间戳 */
    timestamp: number;
}
