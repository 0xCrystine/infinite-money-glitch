/**
 * 数据源聚合 — 统一获取所有 DEX 价格
 */
import { SuiJsonRpcClient } from '@mysten/sui/jsonRpc';
import { PriceQuote } from './types.js';
export { PriceQuote, ArbitrageOpportunity, TriangularOpportunity, TriangularLeg } from './types.js';
/**
 * 获取所有数据源的价格 (Cetus + DeepBook + Turbos + Binance)
 */
export declare function fetchAllPrices(client: SuiJsonRpcClient): Promise<PriceQuote[]>;
