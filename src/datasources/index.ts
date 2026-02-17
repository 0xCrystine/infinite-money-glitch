/**
 * 数据源聚合 — 统一获取所有 DEX 价格
 */

import { SuiJsonRpcClient } from '@mysten/sui/jsonRpc';
import { getAllCetusPrices } from './cetus.js';
import { getAllDeepBookPrices } from './deepbook.js';
import { getAllTurbosPrices } from './turbos.js';
import { PriceQuote } from './types.js';

export { PriceQuote, ArbitrageOpportunity, TriangularOpportunity, TriangularLeg } from './types.js';

/**
 * 获取所有数据源的价格 (Cetus + DeepBook + Turbos + Binance)
 */
export async function fetchAllPrices(client: SuiJsonRpcClient): Promise<PriceQuote[]> {
  const [cetusPrices, deepbookPrices, turbosPrices] = await Promise.all([
    getAllCetusPrices(client),
    getAllDeepBookPrices(client),
    getAllTurbosPrices(client),
  ]);

  return [...cetusPrices, ...deepbookPrices, ...turbosPrices];
}
