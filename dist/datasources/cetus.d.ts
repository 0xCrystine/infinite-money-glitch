/**
 * Cetus CLMM 价格数据源 — 支持多个交易对
 */
import { SuiJsonRpcClient } from '@mysten/sui/jsonRpc';
import { PriceQuote } from './types.js';
/**
 * 获取所有 Cetus 价格 (多个池子)
 */
export declare function getAllCetusPrices(client: SuiJsonRpcClient): Promise<PriceQuote[]>;
