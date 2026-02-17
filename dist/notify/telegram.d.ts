/**
 * Telegram 通知模块
 *
 * 通过 OpenClaw 的 message 工具发送通知，或直接调用 Bot API。
 * 目标: Lambert (chat id: 7787033196)
 */
import { ArbitrageOpportunity, PriceQuote } from '../datasources/types.js';
/**
 * 发送套利机会通知
 */
export declare function notifyArbitrageOpportunity(opp: ArbitrageOpportunity): Promise<void>;
/**
 * 更新统计并在需要时发送摘要
 */
export declare function updateStatsAndReport(scanCount: number, opportunities: ArbitrageOpportunity[], profitableCount: number, quotes: PriceQuote[]): Promise<void>;
/**
 * 发送启动通知
 */
export declare function notifyStartup(mode: string): Promise<void>;
