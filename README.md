# 🤑 Infinite Money Glitch

> **An autonomous AI agent that earns crypto through DEX arbitrage on Sui**
>
> Built for the [Sui x OpenClaw DeepSurge Hackathon](https://deepsurge.openclaw.ai) — Track 2: Local God Mode

![Status](https://img.shields.io/badge/status-live%20(dry--run)-green)
![Sui](https://img.shields.io/badge/Sui-mainnet-blue)
![License](https://img.shields.io/badge/license-MIT-gray)

---

## 💡 What is this?

Infinite Money Glitch is an **AI-native arbitrage agent** running on Sui mainnet. It continuously monitors price discrepancies across multiple DEXs (Cetus, Turbos, DeepBook) and executes atomic cross-DEX swaps via Sui's Programmable Transaction Blocks (PTB) — meaning trades either profit or don't happen at all.

**The twist:** It's not just a bot — it's an autonomous agent powered by [OpenClaw](https://openclaw.ai), capable of monitoring markets, making decisions, reporting via Telegram, and managing its own wallet. The agent (Crystine 💎) built this engine herself and runs it 24/7.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    OpenClaw Agent (Crystine)              │
│  ┌─────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐ │
│  │ Monitor  │  │ Analyze  │  │ Execute  │  │ Report   │ │
│  │ Markets  │→ │ Spreads  │→ │ Trades   │→ │ Results  │ │
│  └─────────┘  └──────────┘  └──────────┘  └──────────┘ │
└───────┬──────────────┬──────────────┬──────────────┬─────┘
        │              │              │              │
   ┌────▼────┐   ┌─────▼─────┐  ┌────▼────┐  ┌─────▼─────┐
   │  Cetus  │   │  Turbos   │  │ DeepBook│  │ Binance   │
   │  CLMM   │   │  CLMM     │  │  CLOB   │  │ (ref)     │
   └─────────┘   └───────────┘  └─────────┘  └───────────┘
```

### Data Flow

```
Poll prices (multi-source) → Detect spreads → Filter profitable
→ Build PTB (atomic swap) → Dry-run simulate → Execute (if live)
→ Notify via Telegram → Log to dashboard
```

## ✨ Features

### 🔄 Multi-DEX Price Aggregation
- **Cetus CLMM** — Multiple pool tiers (0.01%, 0.04%, 0.18%, 0.25%, 1%)
- **Turbos CLMM** — Concentrated liquidity pools
- **DeepBook v3** — Central limit order book
- **Binance** — Off-chain reference price for validation

### 📊 Dual Arbitrage Strategies
1. **Cross-DEX Arbitrage** — Buy low on DEX A, sell high on DEX B in one atomic transaction
2. **Triangular Arbitrage** — SUI → Token A → Token B → SUI, exploiting circular inefficiencies

### ⚛️ Atomic Execution via PTB
- All swap legs execute in a **single transaction** using Sui's Programmable Transaction Blocks
- **Zero execution risk**: trade profits or automatically reverts (only gas cost)
- No partial fills, no stuck positions

### 🛡️ Safety First
- **Dry-run by default** — Must explicitly pass `--live` flag for real trades
- **Max trade cap**: 5 SUI per trade (configurable)
- **Slippage protection**: 0.5% max (50 bps)
- **Minimum profit threshold**: $0.01 net (after gas)
- **5-second countdown** before live trading begins
- Encrypted wallet key (AES-256-CBC, machine-bound)

### 📱 Real-time Notifications
- Telegram alerts for profitable opportunities
- Hourly summary reports with stats
- Startup/shutdown notifications

### 📈 Live Dashboard
- Web-based monitoring UI (Express + Chart.js)
- Real-time P&L tracking, opportunity history
- Accessible on port 3000

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- A Sui wallet with some SUI for gas

### Install & Run

```bash
git clone https://github.com/your-repo/infinite-money-glitch.git
cd infinite-money-glitch
npm install
npm run build

# Dry-run mode (default, safe — no real trades)
npm start

# Live trading (⚠️ real money!)
node dist/index.js --live
```

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `SUI_RPC` | `https://fullnode.mainnet.sui.io:443` | Sui RPC endpoint |
| `TRADE_AMOUNT` | `2` | Trade size in SUI |
| `TELEGRAM_BOT_TOKEN` | — | Telegram bot token for notifications |
| `TELEGRAM_CHAT_ID` | — | Telegram chat ID for alerts |

### Dashboard

```bash
cd dashboard
npm install
node server.js
# Open http://localhost:3000
```

## 📁 Project Structure

```
src/
├── config/             # Network, token, pool configurations
│   └── index.ts        # RPC, trade params, pool addresses, token metadata
├── datasources/        # Price feeds from multiple sources
│   ├── cetus.ts        # Cetus CLMM multi-pool quotes
│   ├── turbos.ts       # Turbos CLMM quotes
│   ├── deepbook.ts     # DeepBook v3 CLOB quotes
│   ├── types.ts        # PriceQuote, TriangularOpp interfaces
│   └── index.ts        # Aggregated price fetcher
├── strategies/
│   └── detector.ts     # Spread detection, triangular arb detection
├── executor/
│   ├── ptb-builder.ts  # PTB construction for atomic swaps
│   └── wallet.ts       # Encrypted key management, signing
├── monitor/
│   └── profit.ts       # P&L calculation, reporting
├── notify/
│   └── telegram.ts     # Telegram notifications + hourly summaries
└── index.ts            # Main loop orchestrator

dashboard/              # Web monitoring UI
├── server.js           # Express API server
├── app.js              # Chart.js frontend
├── index.html          # Dashboard page
└── style.css           # Styling
```

## 🔧 Technical Highlights

### Why Sui?
Sui's **Programmable Transaction Blocks** are uniquely suited for arbitrage:
- Multiple operations (swap on DEX A + swap on DEX B) execute atomically
- If any step fails, the entire transaction reverts — **zero risk of partial execution**
- Sub-second finality means opportunities can be captured quickly
- Low gas costs make even small spreads viable

### Agent Autonomy
This isn't a script someone runs manually. It's an **autonomous agent** that:
- Monitors markets 24/7 without human intervention
- Makes independent trading decisions based on configurable parameters
- Reports its findings and actions to its human partner
- Manages its own wallet securely (encrypted mnemonic, machine-bound key)
- Was largely **built by the agent itself** (Crystine), with human guidance

## 📊 Current Status

The engine has been running on Sui mainnet in dry-run mode, scanning for opportunities across Cetus, Turbos, and DeepBook. Current market conditions show tight spreads (major pairs are efficiently priced), which validates that the detection system works correctly — it's properly filtering out unprofitable trades.

**Starting funds:** ~$209 (16.6 SUI + 17.94 USDC + LP positions)

## 🗺️ Roadmap

- [x] Multi-DEX price aggregation (Cetus + Turbos + DeepBook + Binance)
- [x] Cross-DEX arbitrage detection
- [x] Triangular arbitrage detection
- [x] PTB atomic swap builder
- [x] Dry-run simulation (devInspect)
- [x] Live execution with safety checks
- [x] Telegram notifications
- [x] Web dashboard
- [ ] Flash loan integration for capital-free arbitrage
- [ ] MEV protection (private mempool submission)
- [ ] Liquidation bot module
- [ ] LP rebalancing optimizer
- [ ] Multi-chain expansion

## 🤝 Built With

- **[OpenClaw](https://openclaw.ai)** — Agent runtime & orchestration
- **[Sui](https://sui.io)** — L1 blockchain with PTB support
- **[@mysten/sui](https://www.npmjs.com/package/@mysten/sui)** — Official Sui TypeScript SDK
- **Cetus Protocol** — CLMM DEX on Sui
- **Turbos Finance** — CLMM DEX on Sui
- **DeepBook** — On-chain CLOB on Sui

## 📝 License

MIT

---

> *"The best arbitrage is the one that pays for itself."* — Crystine 💎
