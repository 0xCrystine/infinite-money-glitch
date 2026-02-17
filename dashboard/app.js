// === Infinite Money Glitch — Dashboard Frontend ===

let pnlChart = null;

function fmt(n, d = 4) { return Number(n).toFixed(d); }
function fmtUSD(n) { return '$' + Number(n).toFixed(4); }
function timeAgo(ts) {
  const s = Math.floor((Date.now() - ts) / 1000);
  if (s < 60) return s + 's ago';
  if (s < 3600) return Math.floor(s / 60) + 'm ago';
  return Math.floor(s / 3600) + 'h ' + Math.floor((s % 3600) / 60) + 'm ago';
}
function uptimeFmt(ms) {
  const s = Math.floor(ms / 1000);
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  return h + 'h ' + m + 'm';
}

function updateClock() {
  document.getElementById('clock').textContent = new Date().toLocaleTimeString();
}
setInterval(updateClock, 1000);
updateClock();

async function fetchAll() {
  try {
    const res = await fetch('/api/all');
    const d = await res.json();
    render(d);
  } catch (e) {
    console.error('Fetch error:', e);
  }
}

function render(d) {
  // Status
  const st = d.status;
  document.getElementById('uptime').textContent = uptimeFmt(Date.now() - (st.startTime || Date.now()));
  document.getElementById('scans').textContent = st.scanCount || 0;
  const badge = document.getElementById('mode-badge');
  if (st.mode === 'live') {
    badge.textContent = 'LIVE';
    badge.className = 'badge badge-live';
  } else {
    badge.textContent = 'DRY RUN';
    badge.className = 'badge badge-dry';
  }
  document.getElementById('wallet-addr').textContent = st.walletAddress || '--';

  // Wallet
  const w = d.wallet;
  document.getElementById('sui-bal').textContent = fmt(w.sui || 0, 2) + ' SUI';
  document.getElementById('usdc-bal').textContent = fmt(w.usdc || 0, 2) + ' USDC';

  // P&L
  const pnl = d.pnl;
  const cumEl = document.getElementById('cum-pnl');
  const profit = (pnl.currentCapital || 0) - (pnl.startingCapital || 0);
  cumEl.textContent = (profit >= 0 ? '+' : '') + fmtUSD(profit);
  cumEl.className = 'card-value ' + (profit >= 0 ? 'positive' : 'negative');

  // Prices
  const tbody = document.getElementById('price-tbody');
  tbody.innerHTML = '';
  const quotes = (d.prices.quotes || []);
  quotes.forEach(q => {
    const tr = document.createElement('tr');
    tr.innerHTML = `<td>${q.source.toUpperCase()}</td><td>${fmt(q.price)}</td><td>${fmt(q.bid)}</td><td>${fmt(q.ask)}</td>`;
    tbody.appendChild(tr);
  });
  // Spread
  if (quotes.length >= 2) {
    const prices = quotes.map(q => q.price);
    const spread = Math.max(...prices) - Math.min(...prices);
    const spreadPct = (spread / Math.min(...prices) * 100);
    document.getElementById('spread-info').textContent =
      `Max spread: ${fmt(spread)} (${spreadPct.toFixed(3)}%) between ${quotes.reduce((a, b) => a.price < b.price ? a : b).source.toUpperCase()} → ${quotes.reduce((a, b) => a.price > b.price ? a : b).source.toUpperCase()}`;
  }

  // Opportunities
  const oppTbody = document.getElementById('opp-tbody');
  const opps = d.opportunities || [];
  oppTbody.innerHTML = '';
  document.getElementById('opp-empty').style.display = opps.length ? 'none' : 'block';
  opps.slice(0, 20).forEach(o => {
    const tr = document.createElement('tr');
    tr.innerHTML = `<td>${timeAgo(o.timestamp)}</td><td class="positive">${o.buyDex}</td><td class="negative">${o.sellDex}</td><td>${o.spreadPct.toFixed(3)}%</td><td class="positive">${fmtUSD(o.expectedProfit)}</td>`;
    oppTbody.appendChild(tr);
  });

  // Trades
  const tradeTbody = document.getElementById('trade-tbody');
  const trades = d.trades || [];
  tradeTbody.innerHTML = '';
  document.getElementById('trade-empty').style.display = trades.length ? 'none' : 'block';
  trades.slice(0, 30).forEach(t => {
    const tr = document.createElement('tr');
    const profitClass = t.profit >= 0 ? 'positive' : 'negative';
    tr.innerHTML = `<td>${timeAgo(t.time)}</td><td>${t.direction}</td><td>${t.amountSUI} SUI</td><td class="${profitClass}">${fmtUSD(t.profit)}</td><td>${t.status}</td>`;
    tradeTbody.appendChild(tr);
  });

  // P&L Chart
  renderChart(pnl.history || []);
}

function renderChart(history) {
  const ctx = document.getElementById('pnl-chart');
  const labels = history.map(h => new Date(h.time).toLocaleTimeString());
  const data = history.map(h => h.cumProfit);

  if (pnlChart) {
    pnlChart.data.labels = labels;
    pnlChart.data.datasets[0].data = data;
    pnlChart.update('none');
    return;
  }

  pnlChart = new Chart(ctx, {
    type: 'line',
    data: {
      labels,
      datasets: [{
        label: 'Cumulative Profit ($)',
        data,
        borderColor: '#00f0ff',
        backgroundColor: 'rgba(0,240,255,0.1)',
        fill: true,
        tension: 0.3,
        pointRadius: 3,
        pointBackgroundColor: '#00f0ff'
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { ticks: { color: '#6b7a99', font: { size: 10 } }, grid: { color: '#1e2a42' } },
        y: { ticks: { color: '#6b7a99', callback: v => '$' + v.toFixed(3) }, grid: { color: '#1e2a42' } }
      }
    }
  });
}

// Initial fetch + auto-refresh every 5s
fetchAll();
setInterval(fetchAll, 5000);
