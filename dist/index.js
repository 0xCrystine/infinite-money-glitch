/**
 * Infinite Money Glitch — Sui DEX 跨平台套利引擎
 *
 * 数据源: Cetus CLMM (多池) + Turbos CLMM + DeepBook API + Binance (参考)
 * 策略: 跨 DEX 双腿套利 + 三角套利 (triangular arbitrage)
 * 主循环: 轮询价格 → 检测价差 → 构建 PTB → dry run → (可选) 执行
 * 通知: Telegram (套利机会 + 每小时摘要)
 */
import { SuiJsonRpcClient } from '@mysten/sui/jsonRpc';
import { SUI_RPC, ARBITRAGE, WALLET_ADDRESS } from './config/index.js';
import { fetchAllPrices } from './datasources/index.js';
import { detectArbitrageOpportunities, filterProfitableOpportunities, detectTriangularOpportunities, filterProfitableTriangular, } from './strategies/detector.js';
import { buildArbitragePTB, dryRunArbitrage, signAndExecuteTransaction } from './executor/index.js';
import { printPriceSummary, printOpportunities, printTriangularOpportunities, generateProfitReport, } from './monitor/profit.js';
import { notifyStartup, notifyArbitrageOpportunity, updateStatsAndReport, } from './notify/telegram.js';
// === CLI 参数解析 ===
const LIVE_MODE = process.argv.includes('--live');
const DRY_RUN = !LIVE_MODE;
const TRADE_AMOUNT = Math.min(Number(process.env.TRADE_AMOUNT) || ARBITRAGE.DEFAULT_TRADE_AMOUNT_SUI, ARBITRAGE.MAX_TRADE_AMOUNT_SUI);
async function main() {
    console.log('🚀 Infinite Money Glitch — Sui DEX Arbitrage Engine v0.2');
    console.log(`📡 RPC: ${SUI_RPC}`);
    console.log(`👛 Wallet: ${WALLET_ADDRESS}`);
    console.log(`💰 Trade amount: ${TRADE_AMOUNT} SUI (max: ${ARBITRAGE.MAX_TRADE_AMOUNT_SUI} SUI)`);
    console.log(`🔧 Mode: ${DRY_RUN ? '🧪 DRY RUN (no real trades)' : '⚠️  LIVE TRADING ⚠️'}`);
    console.log(`📡 Data sources: Cetus (multi-pool), Turbos, DeepBook, Binance`);
    console.log(`🔺 Strategies: Cross-DEX arbitrage + Triangular arbitrage`);
    console.log(`🛡️  Safety: min profit $${ARBITRAGE.MIN_PROFIT_USD} | max slippage ${ARBITRAGE.SLIPPAGE_BPS}bps | max trade ${ARBITRAGE.MAX_TRADE_AMOUNT_SUI} SUI`);
    console.log(`⏱️  Poll interval: ${ARBITRAGE.POLL_INTERVAL_MS}ms`);
    console.log('─'.repeat(80));
    if (LIVE_MODE) {
        console.log('');
        console.log('🔴🔴🔴 LIVE MODE ENABLED — REAL TRANSACTIONS WILL BE EXECUTED 🔴🔴🔴');
        console.log('    Press Ctrl+C within 5 seconds to abort...');
        await sleep(5000);
        console.log('    Proceeding with live trading...');
        console.log('');
    }
    const client = new SuiJsonRpcClient({ url: SUI_RPC, network: 'mainnet' });
    // 验证 RPC 连接
    try {
        const balance = await client.getBalance({ owner: WALLET_ADDRESS });
        const suiBal = Number(balance.totalBalance) / 1e9;
        console.log(`✅ Connected. SUI balance: ${suiBal.toFixed(4)} SUI`);
        if (suiBal < TRADE_AMOUNT + 0.1) {
            console.warn(`⚠️  Low balance! Need at least ${TRADE_AMOUNT + 0.1} SUI (trade + gas)`);
        }
    }
    catch (e) {
        console.error(`❌ Failed to connect: ${e.message}`);
        process.exit(1);
    }
    await notifyStartup(DRY_RUN ? 'DRY RUN' : 'LIVE');
    let cycle = 0;
    // === 主循环 ===
    while (true) {
        cycle++;
        console.log(`\n\n🔄 === Cycle #${cycle} @ ${new Date().toISOString()} ===`);
        try {
            // 1. 获取所有价格 (Cetus multi-pool + Turbos + DeepBook + Binance)
            const quotes = await fetchAllPrices(client);
            if (quotes.length < 2) {
                console.log('⚠️  Not enough price quotes to compare');
                await sleep(ARBITRAGE.POLL_INTERVAL_MS);
                continue;
            }
            // 2. 打印价格摘要
            printPriceSummary(quotes);
            // 3. 跨 DEX 双腿套利检测
            const allOpps = detectArbitrageOpportunities(quotes, TRADE_AMOUNT);
            const executableOpps = allOpps.filter((opp) => ['cetus', 'turbos'].includes(opp.buyFrom.source) &&
                ['cetus', 'turbos'].includes(opp.sellTo.source));
            const profitableOpps = filterProfitableOpportunities(executableOpps);
            printOpportunities(allOpps);
            // 4. 三角套利检测 🔺
            const triangularOpps = detectTriangularOpportunities(quotes, TRADE_AMOUNT);
            const profitableTriangular = filterProfitableTriangular(triangularOpps);
            printTriangularOpportunities(triangularOpps);
            if (profitableTriangular.length > 0) {
                console.log(`\n🎯🔺 Found ${profitableTriangular.length} profitable triangular opportunities!`);
                for (const tri of profitableTriangular) {
                    console.log(`   📋 ${tri.path} | Deviation: ${tri.productDeviation.toFixed(6)} | Net: $${tri.netProfitUsd.toFixed(4)}`);
                }
            }
            // 5. 对有利可图的双腿机会: dry run → (可选) 执行
            if (profitableOpps.length > 0) {
                console.log(`\n🎯 Found ${profitableOpps.length} profitable executable opportunities!`);
                for (const opp of profitableOpps) {
                    const report = generateProfitReport(opp);
                    console.log(`\n   📋 ${report.buyDex} → ${report.sellDex}`);
                    console.log(`   💵 Net profit: ${report.netProfit}`);
                    await notifyArbitrageOpportunity(opp);
                    try {
                        const tx = buildArbitragePTB(opp, WALLET_ADDRESS);
                        console.log('   ✅ PTB built successfully');
                        console.log('   🧪 Running simulation (devInspect)...');
                        const dryResult = await dryRunArbitrage(client, tx, WALLET_ADDRESS);
                        console.log(`   ${dryResult.success ? '✅' : '❌'} Simulation: ${dryResult.success ? 'SUCCESS' : 'FAILED'} | Gas: ${dryResult.gasUsed}` +
                            (dryResult.error ? ` | Error: ${dryResult.error}` : ''));
                        if (dryResult.success && LIVE_MODE) {
                            const gasCostSui = Number(dryResult.gasMist) / 1e9;
                            if (gasCostSui > 0.1) {
                                console.log(`   ⚠️  Gas too high (${gasCostSui.toFixed(4)} SUI), skipping`);
                                continue;
                            }
                            console.log('   🔴 Executing LIVE transaction...');
                            const liveResult = await signAndExecuteTransaction(client, tx, WALLET_ADDRESS);
                            if (liveResult.success) {
                                console.log(`   ✅ Transaction SUCCESS!`);
                                console.log(`   📜 Digest: ${liveResult.digest}`);
                                console.log(`   ⛽ Gas: ${liveResult.gasUsed}`);
                                console.log(`   🔗 https://suiscan.xyz/mainnet/tx/${liveResult.digest}`);
                            }
                            else {
                                console.log(`   ❌ Transaction FAILED: ${liveResult.error}`);
                            }
                        }
                        else if (!dryResult.success) {
                            console.log('   ⏭️  Skipping (simulation failed)');
                        }
                        else {
                            console.log('   ℹ️  Dry run only — use --live to execute');
                        }
                    }
                    catch (e) {
                        console.log(`   ❌ Error: ${e.message}`);
                    }
                }
            }
            // 6. 更新统计
            await updateStatsAndReport(1, allOpps, profitableOpps.length, quotes);
        }
        catch (e) {
            console.error(`❌ Cycle error: ${e.message}`);
        }
        await sleep(ARBITRAGE.POLL_INTERVAL_MS);
    }
}
function sleep(ms) {
    return new Promise((resolve) => setTimeout(resolve, ms));
}
main().catch((e) => {
    console.error('Fatal error:', e);
    process.exit(1);
});
//# sourceMappingURL=index.js.map