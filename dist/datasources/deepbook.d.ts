/**
 * DeepBook V3 价格数据源
 *
 * DeepBook V3 package: 0x2c8d603bc51326b8c13cef9dd07031a408a48dddb541963357571b0a1f2e4c52
 * 通过 Sui RPC 查询 DeepBook V3 池子。
 *
 * 备选: 通过 HTTP API 获取价格 (api.deepbook.tech)
 */
import { SuiJsonRpcClient } from '@mysten/sui/jsonRpc';
import { PriceQuote } from './types.js';
/**
 * 获取所有非 Cetus 价格源
 */
export declare function getAllDeepBookPrices(client: SuiJsonRpcClient): Promise<PriceQuote[]>;
