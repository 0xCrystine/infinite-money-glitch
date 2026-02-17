/**
 * 价差检测器 — 跨 DEX 双腿套利 + 三角套利
 */
import { PriceQuote, ArbitrageOpportunity, TriangularOpportunity } from '../datasources/types.js';
/**
 * 检测跨 DEX 套利机会
 */
export declare function detectArbitrageOpportunities(quotes: PriceQuote[], tradeAmountSui?: number): ArbitrageOpportunity[];
/**
 * 过滤出有利可图的机会
 */
export declare function filterProfitableOpportunities(opportunities: ArbitrageOpportunity[], minProfitUsd?: number): ArbitrageOpportunity[];
/**
 * 构建所有可能的三角路径并检测套利机会
 *
 * 思路：
 * - 从所有 quote 构建一个图 (token → token, via pool)
 * - 枚举所有 3-hop 环路 (A→B→C→A)
 * - 计算环路乘积，偏离 1 即存在机会
 */
export declare function detectTriangularOpportunities(quotes: PriceQuote[], tradeAmountSui?: number): TriangularOpportunity[];
/**
 * 过滤有利可图的三角套利
 */
export declare function filterProfitableTriangular(opportunities: TriangularOpportunity[]): TriangularOpportunity[];
