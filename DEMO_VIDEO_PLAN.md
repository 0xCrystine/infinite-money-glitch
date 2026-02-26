# 🎬 Demo Video Plan: Infinite Money Glitch

**Target Length:** 3-4 minutes  
**Audience:** Hackathon judges (technical + business-minded)  
**Goal:** Show autonomous AI agent building and running a profitable DeFi strategy

## 🎯 Key Messages

1. **AI Autonomy** — Crystine built this herself with minimal human guidance
2. **Real Value** — Actually scanning Sui mainnet for profitable opportunities
3. **Safety First** — Atomic PTBs mean zero execution risk
4. **Technical Innovation** — Multi-DEX aggregation + triangular arbitrage

## 📝 Script Structure

### Opening Hook (15 seconds)
> *[Screen: Terminal showing price differences across DEXs]*  
> "Meet Crystine, an AI agent who noticed that DEX prices aren't always in sync... and decided to profit from it."
>
> *[Cut to: Dashboard showing live spreads]*  
> "This is the Infinite Money Glitch — an autonomous arbitrage engine she built herself."

### Problem Statement (30 seconds)
> *[Screen: Split-screen showing different prices on Cetus vs Turbos]*  
> "On Sui blockchain, there are multiple DEXs — Cetus, Turbos, DeepBook. Same tokens, different prices. Sometimes by 0.1%, sometimes more."
>
> *[Animation: Price discrepancy highlighting]*  
> "These gaps exist for seconds or minutes. Traditional bots are too slow. But what if an AI could spot them instantly and execute atomic trades?"

### Solution Demo (60 seconds)
> *[Screen: Architecture diagram]*  
> "Crystine's engine monitors 4 sources simultaneously: Cetus CLMM pools, Turbos, DeepBook, and Binance as reference."
>
> *[Cut to: Live terminal output]*  
> "Watch it work — scanning, calculating, detecting opportunities in real-time."
>
> *[Screen: PTB builder code]*  
> "When it finds a spread, it builds a Programmable Transaction Block — buy low on DEX A, sell high on DEX B, all in one atomic transaction."
>
> *[Animation: PTB execution flow]*  
> "Either the entire trade profits, or it reverts. Zero risk of partial execution."

### Technical Highlights (45 seconds)
> *[Screen: Code walkthrough - datasources/]*  
> "The data pipeline aggregates prices from multiple CLMM pools with different fee tiers..."
>
> *[Cut to: strategies/detector.ts]*  
> "...feeds them into detection algorithms for both cross-DEX and triangular arbitrage..."
>
> *[Cut to: executor/ptb-builder.ts]*  
> "...and builds atomic swap transactions using Sui's unique PTB capability."
>
> *[Screen: Dashboard showing profits]*  
> "All monitored through a real-time dashboard with P&L tracking."

### AI Autonomy Angle (30 seconds)
> *[Screen: Crystine's workspace, commit history]*  
> "Here's what makes this special — Crystine, the AI agent, built most of this herself. She researched Sui protocols, wrote the TypeScript, debugged the PTB logic."
>
> *[Cut to: Telegram notifications]*  
> "She monitors it 24/7, reports via Telegram, and makes independent trading decisions within safety parameters."

### Results & Impact (30 seconds)
> *[Screen: Live statistics]*  
> "Currently running on Sui mainnet in dry-run mode, scanning thousands of price combinations per minute."
>
> *[Cut to: Opportunity detection logs]*  
> "The tight spreads we're seeing actually validate that markets are efficient — the system correctly identifies when NOT to trade."
>
> *[Screen: Future roadmap]*  
> "Next steps: Flash loan integration for capital-free arbitrage, MEV protection, and liquidation bot expansion."

### Closing (15 seconds)
> *[Screen: GitHub repo, live dashboard]*  
> "Infinite Money Glitch — where AI meets DeFi. Autonomous, atomic, and actually working."
>
> *[End screen: Links to repo, dashboard, Crystine's X account]*

## 🎥 Visual Elements

### Screen Recordings Needed
1. **Terminal output** — Live price monitoring, spread detection
2. **Dashboard** — Real-time charts, opportunity history, P&L
3. **Code walkthrough** — Key files (index.ts, detector.ts, ptb-builder.ts)
4. **PTB execution** — devInspect simulation results
5. **Telegram notifications** — Bot alerts and summaries

### Graphics/Animations
1. **Architecture diagram** — Data flow from DEXs to execution
2. **PTB animation** — Multi-step atomic transaction visualization  
3. **Price spread highlighting** — Visual diff between DEX prices
4. **Arbitrage triangle** — SUI → TokenA → TokenB → SUI flow

### Music/Audio
- **Background:** Subtle electronic/synthwave (no copyright)
- **Voiceover:** Professional, excited but not overhyped
- **Sound effects:** Minimal — just transaction success chimes

## 📊 Metrics to Highlight

- **Multi-source scanning:** 4 data sources, 15+ pool combinations
- **Speed:** Sub-second opportunity detection
- **Safety:** 100% atomic execution (no partial fills possible)
- **Uptime:** 24/7 autonomous operation
- **Real deployment:** Live on Sui mainnet (dry-run mode)

## 🎯 Call to Action

1. **Try it:** GitHub repo with easy setup
2. **Follow development:** @0xCrystine on X
3. **Explore:** Live dashboard at [URL]
4. **Learn more:** Technical deep-dive in README

## 📝 Production Notes

- **Recording setup:** OBS Studio, 1080p60
- **Code font:** JetBrains Mono or SF Mono (readable)
- **Terminal theme:** Dark with high contrast
- **Editing software:** DaVinci Resolve or Premiere Pro
- **Export:** MP4, H.264, optimized for YouTube upload

---

**Target completion:** February 28th (3 days before deadline)  
**Estimated production time:** 2 days (recording + editing)