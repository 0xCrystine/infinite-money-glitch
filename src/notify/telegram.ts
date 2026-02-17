/**
 * Telegram 通知模块
 *
 * 通过 OpenClaw 的 message 工具发送通知，或直接调用 Bot API。
 * 目标: Lambert (chat id: 7787033196)
 */

import { ArbitrageOpportunity, PriceQuote } from '../datasources/types.js';
import { generateProfitReport } from '../monitor/profit.js';

const LAMBERT_CHAT_ID = '7787033196';

// === 统计追踪 ===
interface Stats {
  totalScans: number;
  totalOpportunities: number;
  profitableOpportunities: number;
  lastReportTime: number;
}

const stats: Stats = {
  totalScans: 0,
  totalOpportunities: 0,
  profitableOpportunities: 0,
  lastReportTime: Date.now(),
};

const REPORT_INTERVAL_MS = 60 * 60 * 1000; // 每小时发一次摘要

/**
 * 通过 OpenClaw message 工具发送 Telegram 消息
 * 这里用 HTTP 调用本地 OpenClaw gateway
 */
async function sendTelegramMessage(text: string): Promise<void> {
  try {
    // 直接输出到 console，同时尝试通过 OpenClaw 发送
    console.log(`📨 [Telegram] ${text.slice(0, 100)}...`);

    // 方式1: 尝试通过 OpenClaw gateway 的 REST API
    // OpenClaw 运行在本地，我们可以用 message 工具
    // 但在 TypeScript 中，我们直接打印并由外部脚本捕获
    // 或者写到文件让 OpenClaw 读取

    // 方式2: 写到通知文件，由 wrapper 脚本发送
    const fs = await import('fs');
    const notifyPath = '/tmp/img-notifications.jsonl';
    const entry = JSON.stringify({
      chatId: LAMBERT_CHAT_ID,
      text,
      timestamp: Date.now(),
    });
    fs.appendFileSync(notifyPath, entry + '\n');
  } catch (e) {
    console.warn(`[Telegram] Failed to queue message: ${(e as Error).message}`);
  }
}

/**
 * 发送套利机会通知
 */
export async function notifyArbitrageOpportunity(opp: ArbitrageOpportunity): Promise<void> {
  const report = generateProfitReport(opp);
  const msg = [
    '🚨 *套利机会发现!*',
    '',
    `📈 买入: ${opp.buyFrom.source} @ ${report.buyPrice}`,
    `📉 卖出: ${opp.sellTo.source} @ ${report.sellPrice}`,
    `💰 价差: ${report.spreadPct}`,
    `💵 预估净利润: ${report.netProfit}`,
    `📊 交易量: ${report.tradeAmount}`,
    '',
    `⏰ ${new Date().toISOString()}`,
  ].join('\n');

  await sendTelegramMessage(msg);
}

/**
 * 更新统计并在需要时发送摘要
 */
export async function updateStatsAndReport(
  scanCount: number,
  opportunities: ArbitrageOpportunity[],
  profitableCount: number,
  quotes: PriceQuote[],
): Promise<void> {
  stats.totalScans += scanCount;
  stats.totalOpportunities += opportunities.length;
  stats.profitableOpportunities += profitableCount;

  // 检查是否到了发送摘要的时间
  const now = Date.now();
  if (now - stats.lastReportTime >= REPORT_INTERVAL_MS) {
    await sendHourlySummary(quotes);
    stats.lastReportTime = now;
    // 重置周期统计
    stats.totalScans = 0;
    stats.totalOpportunities = 0;
    stats.profitableOpportunities = 0;
  }
}

/**
 * 发送每小时状态摘要
 */
async function sendHourlySummary(quotes: PriceQuote[]): Promise<void> {
  const priceLines = quotes.map(
    (q) => `  ${q.source}: $${q.midPrice.toFixed(4)}`
  ).join('\n');

  const msg = [
    '📊 *每小时状态摘要*',
    '',
    `🔄 扫描次数: ${stats.totalScans}`,
    `🔍 发现机会: ${stats.totalOpportunities}`,
    `✅ 有利可图: ${stats.profitableOpportunities}`,
    '',
    '💲 *当前价格:*',
    priceLines,
    '',
    `⏰ ${new Date().toISOString()}`,
  ].join('\n');

  await sendTelegramMessage(msg);
}

/**
 * 发送启动通知
 */
export async function notifyStartup(mode: string): Promise<void> {
  const msg = [
    '🚀 *Infinite Money Glitch 启动*',
    '',
    `🔧 模式: ${mode}`,
    `📡 数据源: Cetus, DeepBook, Turbos, Binance`,
    `⏰ ${new Date().toISOString()}`,
  ].join('\n');

  await sendTelegramMessage(msg);
}
