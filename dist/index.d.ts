/**
 * Infinite Money Glitch — Sui DEX 跨平台套利引擎
 *
 * 数据源: Cetus CLMM (多池) + Turbos CLMM + DeepBook API + Binance (参考)
 * 策略: 跨 DEX 双腿套利 + 三角套利 (triangular arbitrage)
 * 主循环: 轮询价格 → 检测价差 → 构建 PTB → dry run → (可选) 执行
 * 通知: Telegram (套利机会 + 每小时摘要)
 */
export {};
