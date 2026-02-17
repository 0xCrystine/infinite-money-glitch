/**
 * Turbos Finance CLMM 价格数据源
 *
 * Turbos 是 Sui 上的 CLMM DEX，类似 Cetus。
 * 通过 RPC 直接查询池子对象获取 sqrt_price。
 */
import { SuiJsonRpcClient } from '@mysten/sui/jsonRpc';
import { PriceQuote } from './types.js';
/**
 * 从 Turbos 池子获取 SUI/USDC 价格
 */
export declare function getTurbosPrice(client: SuiJsonRpcClient): Promise<PriceQuote>;
/**
 * 获取所有 Turbos 价格
 */
export declare function getAllTurbosPrices(client: SuiJsonRpcClient): Promise<PriceQuote[]>;
