/**
 * Cetus CLMM 价格数据源 — 支持多个交易对
 */

import { SuiJsonRpcClient } from '@mysten/sui/jsonRpc';
import { CETUS_POOLS, CetusPoolConfig, DECIMALS } from '../config/index.js';
import { PriceQuote } from './types.js';

/** 从 sqrt_price (Q64.64 定点数) 转换为实际价格 */
function sqrtPriceToPrice(sqrtPriceX64: bigint, decimalsA: number, decimalsB: number): number {
  const sqrtPrice = Number(sqrtPriceX64) / 2 ** 64;
  const rawPrice = sqrtPrice * sqrtPrice;
  return rawPrice * 10 ** (decimalsA - decimalsB);
}

/**
 * 从 Cetus 池子获取价格
 */
async function getCetusPoolPrice(client: SuiJsonRpcClient, pool: CetusPoolConfig): Promise<PriceQuote> {
  const obj = await client.getObject({
    id: pool.poolId,
    options: { showContent: true },
  });

  if (!obj.data?.content || obj.data.content.dataType !== 'moveObject') {
    throw new Error(`Failed to fetch Cetus pool ${pool.label} (${pool.poolId})`);
  }

  const fields = obj.data.content.fields as any;
  const sqrtPriceX64 = BigInt(fields.sqrt_price || fields.current_sqrt_price);

  const decimalsA = DECIMALS[pool.coinA] ?? 9;
  const decimalsB = DECIMALS[pool.coinB] ?? 9;

  // price = coinB per coinA
  const price = sqrtPriceToPrice(sqrtPriceX64, decimalsA, decimalsB);

  const feeRate = Number(fields.swap_fee_rate || 2500) / 1_000_000;
  const bidPrice = price * (1 - feeRate);
  const askPrice = price * (1 + feeRate);

  return {
    source: 'cetus',
    poolId: pool.poolId,
    baseToken: pool.coinA,
    quoteToken: pool.coinB,
    bidPrice,
    askPrice,
    midPrice: price,
    feeRate,
    timestamp: Date.now(),
  };
}

/**
 * 获取所有 Cetus 价格 (多个池子)
 */
export async function getAllCetusPrices(client: SuiJsonRpcClient): Promise<PriceQuote[]> {
  const results: PriceQuote[] = [];

  // Fetch all pools in parallel
  const promises = CETUS_POOLS.map(async (pool) => {
    try {
      return await getCetusPoolPrice(client, pool);
    } catch (e) {
      console.warn(`[Cetus] ${pool.label} failed: ${(e as Error).message}`);
      return null;
    }
  });

  const settled = await Promise.all(promises);
  for (const q of settled) {
    if (q) results.push(q);
  }

  return results;
}
