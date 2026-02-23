# Hackathon Demo Final Verification Checklist

## Pre-Demo Setup (5 minutes before)
- [ ] Navigate to project directory: `/root/.openclaw/workspace/projects/infinite-money-glitch/`
- [ ] Check all services are running:
  - [ ] `pm2 status` - verify arbitrage engine is online
  - [ ] `curl http://localhost:8080/health` - API health check
  - [ ] `python3 -c "from capybot import CapybotAPI; print('OK')"` - Python imports working
- [ ] Prepare terminal windows:
  - [ ] Window 1: Arbitrage engine logs (`pm2 logs arbitrage-engine`)
  - [ ] Window 2: Manual commands (`cd /root/.openclaw/workspace/projects/infinite-money-glitch/`)
  - [ ] Window 3: Price monitoring (`python3 scripts/monitor_prices.py`)
- [ ] Test wallet connection: `python3 scripts/wallet_status.py`
- [ ] Have demo script ready: `/root/.openclaw/workspace/projects/infinite-money-glitch/PITCH_SCRIPT.md`

## Live Demo Flow (2 minutes)
### Opening (15 seconds)
- [ ] Show project overview: "Infinite Money Glitch - Sui DEX Arbitrage Engine"
- [ ] State the problem: "DEX price differences = profit opportunities"

### Core Demo (60 seconds)
- [ ] **Price Monitoring**: Show live price differences between Cetus/Turbos/Binance
- [ ] **Engine Status**: Display PM2 dashboard showing 24/7 operation
- [ ] **Real Transaction**: Show recent arbitrage transaction in block explorer
- [ ] **Profit Calculation**: Demonstrate profit after gas fees

### Technical Highlights (30 seconds)
- [ ] **7 Strategies**: Quick show of strategy files
- [ ] **Real-time Data**: API integrations (Cetus, Turbos, Binance)
- [ ] **Gas Optimization**: PTB (Programmable Transaction Blocks)
- [ ] **Risk Management**: Safety thresholds and position sizing

### Closing (15 seconds)
- [ ] **Impact**: "Automated profit generation from market inefficiencies"
- [ ] **Future**: "Expanding to more DEXs and strategies"

## Post-Demo Questions Prep
- [ ] **"How much profit?"**: Show transaction history with actual numbers
- [ ] **"Gas costs?"**: Explain PTB batching reduces fees by ~60%
- [ ] **"Risk management?"**: Detail safety fuses and position limits
- [ ] **"Scalability?"**: Multi-DEX expansion roadmap
- [ ] **"Code quality?"**: Highlight error handling and monitoring

## Technical Backup Plans
- [ ] If live demo fails: Use pre-recorded terminal session
- [ ] If API is down: Show static screenshots of working system  
- [ ] If network issues: Use local testnet mode
- [ ] Emergency slide deck: Key screenshots and architecture diagram

## Success Metrics to Highlight
- [ ] 7 arbitrage strategies implemented
- [ ] 24/7 uptime tracking
- [ ] Real profitable transactions on mainnet
- [ ] Multi-DEX price integration (3+ sources)
- [ ] Gas-optimized PTB transactions
- [ ] Comprehensive error handling and recovery

## Final Check (30 seconds before)
- [ ] All services green in PM2
- [ ] Wallet has sufficient SUI for demo transactions
- [ ] Screenshots ready as backup
- [ ] Confident with 2-minute script timing
- [ ] Judges' attention captured with opening hook