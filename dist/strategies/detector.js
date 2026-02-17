/**
 * 价差检测器 — 跨 DEX 双腿套利 + 三角套利
 */
import { ARBITRAGE, DECIMALS, COINS, coinSymbol } from '../config/index.js';
// ============================================================
// 1. 跨 DEX 双腿套利 (原有逻辑)
// ============================================================
/**
 * 检测跨 DEX 套利机会
 */
export function detectArbitrageOpportunities(quotes, tradeAmountSui = ARBITRAGE.DEFAULT_TRADE_AMOUNT_SUI) {
    const opportunities = [];
    // SUI/USDC 价格 (取中位数)
    const suiUsdcQuotes = quotes.filter(q => q.baseToken === COINS.SUI && q.quoteToken === COINS.USDC);
    const midPrices = suiUsdcQuotes.map(q => q.midPrice).filter(p => p > 0);
    if (midPrices.length === 0)
        return opportunities;
    const suiPriceUsd = midPrices.sort((a, b) => a - b)[Math.floor(midPrices.length / 2)];
    const gasCostSui = ARBITRAGE.ESTIMATED_GAS_COST / 10 ** DECIMALS[COINS.SUI];
    const gasCostUsd = gasCostSui * suiPriceUsd;
    const tradeAmountRaw = BigInt(Math.floor(tradeAmountSui * 10 ** DECIMALS[COINS.SUI]));
    // 只比较同一交易对的报价
    for (let i = 0; i < quotes.length; i++) {
        for (let j = 0; j < quotes.length; j++) {
            if (i === j)
                continue;
            if (quotes[i].source === quotes[j].source && quotes[i].poolId === quotes[j].poolId)
                continue;
            // 必须是同一交易对
            if (quotes[i].baseToken !== quotes[j].baseToken || quotes[i].quoteToken !== quotes[j].quoteToken)
                continue;
            const buyQuote = quotes[i];
            const sellQuote = quotes[j];
            const spreadPct = ((sellQuote.bidPrice - buyQuote.askPrice) / buyQuote.askPrice) * 100;
            const grossProfitUsd = (sellQuote.bidPrice - buyQuote.askPrice) * tradeAmountSui;
            const slippageCost = (ARBITRAGE.SLIPPAGE_BPS / 10000) * tradeAmountSui * suiPriceUsd;
            const netProfitUsd = grossProfitUsd - gasCostUsd - slippageCost;
            opportunities.push({
                buyFrom: buyQuote,
                sellTo: sellQuote,
                spreadPct,
                tradeAmountRaw,
                grossProfitUsd,
                gasCostUsd,
                netProfitUsd,
                timestamp: Date.now(),
            });
        }
    }
    opportunities.sort((a, b) => b.netProfitUsd - a.netProfitUsd);
    return opportunities;
}
/**
 * 过滤出有利可图的机会
 */
export function filterProfitableOpportunities(opportunities, minProfitUsd = ARBITRAGE.MIN_PROFIT_USD) {
    return opportunities.filter((opp) => opp.netProfitUsd >= minProfitUsd);
}
// ============================================================
// 2. 三角套利 (Triangular Arbitrage)
// ============================================================
/**
 * 构建所有可能的三角路径并检测套利机会
 *
 * 思路：
 * - 从所有 quote 构建一个图 (token → token, via pool)
 * - 枚举所有 3-hop 环路 (A→B→C→A)
 * - 计算环路乘积，偏离 1 即存在机会
 */
export function detectTriangularOpportunities(quotes, tradeAmountSui = ARBITRAGE.DEFAULT_TRADE_AMOUNT_SUI) {
    const opportunities = [];
    // 参考 SUI 价格 (USD)
    const suiUsdcQuotes = quotes.filter(q => q.baseToken === COINS.SUI && q.quoteToken === COINS.USDC);
    const suiPriceUsd = suiUsdcQuotes.length > 0
        ? suiUsdcQuotes.reduce((s, q) => s + q.midPrice, 0) / suiUsdcQuotes.length
        : 3.5; // fallback
    const gasCostSui = ARBITRAGE.ESTIMATED_GAS_COST / 10 ** DECIMALS[COINS.SUI];
    const gasCostUsd = gasCostSui * suiPriceUsd;
    // 三角套利需要 3 笔 swap，gas 更高
    const totalGasCostUsd = gasCostUsd * 3;
    const slippagePct = ARBITRAGE.SLIPPAGE_BPS / 10000;
    const edges = [];
    for (const q of quotes) {
        // 只使用链上 DEX 的报价做三角套利
        if (q.source === 'binance')
            continue;
        // a2b 方向: baseToken → quoteToken, rate = midPrice * (1 - fee)
        edges.push({
            from: q.baseToken,
            to: q.quoteToken,
            rate: q.midPrice * (1 - q.feeRate),
            midPrice: q.midPrice,
            feeRate: q.feeRate,
            a2b: true,
            source: q.source,
            poolId: q.poolId,
        });
        // b2a 方向: quoteToken → baseToken, rate = (1/midPrice) * (1 - fee)
        if (q.midPrice > 0) {
            edges.push({
                from: q.quoteToken,
                to: q.baseToken,
                rate: (1 / q.midPrice) * (1 - q.feeRate),
                midPrice: 1 / q.midPrice,
                feeRate: q.feeRate,
                a2b: false,
                source: q.source,
                poolId: q.poolId,
            });
        }
    }
    // 收集所有代币
    const tokens = new Set();
    for (const e of edges) {
        tokens.add(e.from);
        tokens.add(e.to);
    }
    // 枚举三角路径: A → B → C → A
    const tokenList = Array.from(tokens);
    for (const startToken of tokenList) {
        const edgesFrom = (t) => edges.filter(e => e.from === t);
        for (const leg1 of edgesFrom(startToken)) {
            if (leg1.to === startToken)
                continue; // 不能回到自己
            for (const leg2 of edgesFrom(leg1.to)) {
                if (leg2.to === startToken)
                    continue; // 需要 3 跳，不是 2 跳
                if (leg2.to === leg1.from && leg2.poolId === leg1.poolId)
                    continue; // 不走回头路
                for (const leg3 of edgesFrom(leg2.to)) {
                    if (leg3.to !== startToken)
                        continue; // 必须回到起点
                    // 避免在同一个池子上做两次交易
                    if (leg3.poolId === leg2.poolId || leg3.poolId === leg1.poolId)
                        continue;
                    // 计算乘积
                    const product = leg1.rate * leg2.rate * leg3.rate;
                    // 只记录有意义的偏差
                    if (product < 0.99 || product > 1.01 || product === 0)
                        continue;
                    const profitPct = (product - 1) * 100;
                    // 净利润估算
                    const tradeValueUsd = tradeAmountSui * suiPriceUsd;
                    const grossProfitUsd = tradeValueUsd * (product - 1);
                    const slippageCostUsd = tradeValueUsd * slippagePct * 3; // 3 次滑点
                    const netProfitUsd = grossProfitUsd - totalGasCostUsd - slippageCostUsd;
                    const legs = [
                        { source: leg1.source, poolId: leg1.poolId, tokenIn: leg1.from, tokenOut: leg1.to, a2b: leg1.a2b, effectiveRate: leg1.rate, midPrice: leg1.midPrice, feeRate: leg1.feeRate },
                        { source: leg2.source, poolId: leg2.poolId, tokenIn: leg2.from, tokenOut: leg2.to, a2b: leg2.a2b, effectiveRate: leg2.rate, midPrice: leg2.midPrice, feeRate: leg2.feeRate },
                        { source: leg3.source, poolId: leg3.poolId, tokenIn: leg3.from, tokenOut: leg3.to, a2b: leg3.a2b, effectiveRate: leg3.rate, midPrice: leg3.midPrice, feeRate: leg3.feeRate },
                    ];
                    const pathStr = legs.map(l => coinSymbol(l.tokenIn)).join(' → ') + ' → ' + coinSymbol(startToken);
                    opportunities.push({
                        legs,
                        path: pathStr,
                        productDeviation: product,
                        profitPct,
                        netProfitUsd,
                        direction: product > 1 ? 'forward' : 'reverse',
                        timestamp: Date.now(),
                    });
                }
            }
        }
    }
    // 去重 (同一组池子只保留最优方向)
    const seen = new Set();
    const deduped = [];
    opportunities.sort((a, b) => Math.abs(b.profitPct) - Math.abs(a.profitPct));
    for (const opp of opportunities) {
        const key = opp.legs.map(l => l.poolId).sort().join('|');
        if (seen.has(key))
            continue;
        seen.add(key);
        deduped.push(opp);
    }
    return deduped;
}
/**
 * 过滤有利可图的三角套利
 */
export function filterProfitableTriangular(opportunities) {
    return opportunities.filter(opp => opp.netProfitUsd > ARBITRAGE.MIN_PROFIT_USD &&
        (opp.productDeviation > ARBITRAGE.TRIANGULAR_MIN_DEVIATION ||
            opp.productDeviation < (1 / ARBITRAGE.TRIANGULAR_MIN_DEVIATION)));
}
//# sourceMappingURL=detector.js.map