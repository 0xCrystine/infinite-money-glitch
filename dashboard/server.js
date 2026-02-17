const express = require('express');
const fs = require('fs');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

// Serve static files
app.use(express.static(__dirname));

// Data directory — engine writes JSON files here
const DATA_DIR = path.join(__dirname, 'data');
if (!fs.existsSync(DATA_DIR)) fs.mkdirSync(DATA_DIR, { recursive: true });

// Helper: read JSON file or return default
function readJSON(filename, fallback) {
  const fp = path.join(DATA_DIR, filename);
  try {
    return JSON.parse(fs.readFileSync(fp, 'utf8'));
  } catch {
    return fallback;
  }
}

// Seed demo data if files don't exist
function seedDemoData() {
  const files = {
    'status.json': {
      startTime: Date.now() - 3600000,
      scanCount: 142,
      mode: 'dry_run',
      walletAddress: '0xb00dac33f162b74158925984bd2ff6e2112ad23e3f6de1dda80bcbc6b797c620'
    },
    'prices.json': {
      updatedAt: Date.now(),
      quotes: [
        { source: 'cetus', pair: 'SUI/USDC', price: 3.4521, bid: 3.4510, ask: 3.4532 },
        { source: 'turbos', pair: 'SUI/USDC', price: 3.4567, bid: 3.4555, ask: 3.4579 },
        { source: 'binance', pair: 'SUI/USDC', price: 3.4545, bid: 3.4540, ask: 3.4550 }
      ]
    },
    'opportunities.json': [
      { id: 1, buyDex: 'cetus', sellDex: 'turbos', spreadPct: 0.133, expectedProfit: 0.042, amount: 5, timestamp: Date.now() - 60000 },
      { id: 2, buyDex: 'turbos', sellDex: 'cetus', spreadPct: 0.087, expectedProfit: 0.021, amount: 5, timestamp: Date.now() - 300000 }
    ],
    'trades.json': [
      { id: 1, time: Date.now() - 7200000, direction: 'cetus→turbos', amountSUI: 5, profit: 0.032, status: 'simulated', txDigest: null },
      { id: 2, time: Date.now() - 5400000, direction: 'turbos→cetus', amountSUI: 5, profit: -0.005, status: 'simulated', txDigest: null },
      { id: 3, time: Date.now() - 3600000, direction: 'cetus→turbos', amountSUI: 5, profit: 0.041, status: 'simulated', txDigest: null }
    ],
    'pnl.json': {
      startingCapital: 210,
      currentCapital: 210.068,
      history: [
        { time: Date.now() - 7200000, cumProfit: 0.032 },
        { time: Date.now() - 5400000, cumProfit: 0.027 },
        { time: Date.now() - 3600000, cumProfit: 0.068 }
      ]
    },
    'wallet.json': {
      sui: 58.234,
      usdc: 12.45,
      updatedAt: Date.now()
    }
  };

  for (const [name, data] of Object.entries(files)) {
    const fp = path.join(DATA_DIR, name);
    if (!fs.existsSync(fp)) {
      fs.writeFileSync(fp, JSON.stringify(data, null, 2));
    }
  }
}

seedDemoData();

// API endpoints
app.get('/api/status', (_req, res) => res.json(readJSON('status.json', {})));
app.get('/api/prices', (_req, res) => res.json(readJSON('prices.json', { quotes: [] })));
app.get('/api/opportunities', (_req, res) => res.json(readJSON('opportunities.json', [])));
app.get('/api/trades', (_req, res) => res.json(readJSON('trades.json', [])));
app.get('/api/pnl', (_req, res) => res.json(readJSON('pnl.json', { history: [] })));
app.get('/api/wallet', (_req, res) => res.json(readJSON('wallet.json', {})));

// All data in one call
app.get('/api/all', (_req, res) => {
  res.json({
    status: readJSON('status.json', {}),
    prices: readJSON('prices.json', { quotes: [] }),
    opportunities: readJSON('opportunities.json', []),
    trades: readJSON('trades.json', []),
    pnl: readJSON('pnl.json', { history: [] }),
    wallet: readJSON('wallet.json', {})
  });
});

app.listen(PORT, () => {
  console.log(`🖥️  Dashboard running at http://localhost:${PORT}`);
  console.log(`📂 Data dir: ${DATA_DIR}`);
});
