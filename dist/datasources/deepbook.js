/**
 * DeepBook V3 价格数据源
 *
 * DeepBook V3 package: 0x2c8d603bc51326b8c13cef9dd07031a408a48dddb541963357571b0a1f2e4c52
 * 通过 Sui RPC 查询 DeepBook V3 池子。
 *
 * 备选: 通过 HTTP API 获取价格 (api.deepbook.tech)
 */
import { COINS } from '../config/index.js';
// DeepBook V3 已知 SUI/USDC 池子
const DEEPBOOK_V3_PACKAGE = '0x2c8d603bc51326b8c13cef9dd07031a408a48dddb541963357571b0a1f2e4c52';
/**
 * 通过 DeepBook HTTP API 获取价格
 * 这是最可靠的方式
 */
async function fetchDeepBookPriceFromAPI() {
    try {
        const resp = await fetch('https://deepbook-indexer.mainnet.mystenlabs.com/get_net_price?base=SUI&quote=USDC');
        if (!resp.ok)
            throw new Error(`HTTP ${resp.status}`);
        const data = await resp.json();
        if (data && typeof data === 'object') {
            // API 返回格式可能是 { best_bid_price, best_ask_price } 或类似
            let bidPrice = 0, askPrice = 0, midPrice = 0;
            if (data.best_bid_price !== undefined) {
                bidPrice = Number(data.best_bid_price);
                askPrice = Number(data.best_ask_price || data.best_bid_price * 1.002);
                midPrice = (bidPrice + askPrice) / 2;
            }
            else if (data.price !== undefined) {
                midPrice = Number(data.price);
                bidPrice = midPrice * 0.999;
                askPrice = midPrice * 1.001;
            }
            else if (typeof data === 'number') {
                midPrice = data;
                bidPrice = midPrice * 0.999;
                askPrice = midPrice * 1.001;
            }
            if (midPrice > 0) {
                return {
                    source: 'deepbook-api',
                    poolId: 'deepbook-v3-sui-usdc',
                    baseToken: COINS.SUI,
                    quoteToken: COINS.USDC,
                    bidPrice,
                    askPrice,
                    midPrice,
                    feeRate: 0,
                    timestamp: Date.now(),
                };
            }
        }
    }
    catch (e) {
        // API 可能不可用，跳过
    }
    return null;
}
/**
 * 备选: 从 CoinGecko/外部源获取参考价格
 * 用于对比 DEX 价格的"真实"市场价
 */
async function fetchExternalPrice() {
    try {
        const resp = await fetch('https://api.binance.com/api/v3/ticker/bookTicker?symbol=SUIUSDC');
        if (!resp.ok) {
            // Try SUIUSDT
            const resp2 = await fetch('https://api.binance.com/api/v3/ticker/bookTicker?symbol=SUIUSDT');
            if (!resp2.ok)
                return null;
            const data = await resp2.json();
            return {
                source: 'binance',
                poolId: 'binance-sui-usdt',
                baseToken: COINS.SUI,
                quoteToken: COINS.USDC,
                bidPrice: Number(data.bidPrice),
                askPrice: Number(data.askPrice),
                midPrice: (Number(data.bidPrice) + Number(data.askPrice)) / 2,
                feeRate: 0,
                timestamp: Date.now(),
            };
        }
        const data = await resp.json();
        return {
            source: 'binance',
            poolId: 'binance-sui-usdc',
            baseToken: COINS.SUI,
            quoteToken: COINS.USDC,
            bidPrice: Number(data.bidPrice),
            askPrice: Number(data.askPrice),
            midPrice: (Number(data.bidPrice) + Number(data.askPrice)) / 2,
            feeRate: 0,
            timestamp: Date.now(),
        };
    }
    catch {
        return null;
    }
}
/**
 * 获取所有非 Cetus 价格源
 */
export async function getAllDeepBookPrices(client) {
    const results = [];
    // 尝试 DeepBook API
    const dbPrice = await fetchDeepBookPriceFromAPI();
    if (dbPrice)
        results.push(dbPrice);
    // 尝试 Binance 作为外部参考
    const extPrice = await fetchExternalPrice();
    if (extPrice)
        results.push(extPrice);
    if (results.length === 0) {
        console.warn('[DeepBook/External] No external prices available');
    }
    return results;
}
//# sourceMappingURL=deepbook.js.map