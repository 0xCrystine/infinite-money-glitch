#!/usr/bin/env python3
"""
SUI Price Crash Data Fetcher
Integrates CoinGecko API to fetch historical price data for hackathon demo
"""

import requests
import json
import time
from datetime import datetime, timedelta

def fetch_sui_current_price():
    """Fetch current SUI price from CoinGecko"""
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=sui&vs_currencies=usd&include_24hr_change=true"
        response = requests.get(url)
        data = response.json()
        return {
            "price": data["sui"]["usd"],
            "change_24h": data["sui"]["usd_24h_change"],
            "timestamp": int(time.time())
        }
    except Exception as e:
        print(f"Error fetching price: {e}")
        return None

def create_demo_crash_data():
    """Create realistic demo data for price crash simulation"""
    current_price = 0.93263  # Current SUI price from API
    
    # Simulate a crash scenario (e.g., market manipulation or flash crash)
    crash_timestamps = []
    base_timestamp = int(time.time()) - 86400  # 24 hours ago
    
    demo_data = []
    price = current_price * 1.1  # Start 10% higher
    
    # Normal trading for first few hours
    for i in range(6):
        timestamp = base_timestamp + (i * 3600)  # hourly
        price *= (0.98 + 0.04 * (i % 2))  # Small fluctuations
        demo_data.append([timestamp * 1000, price])
    
    # CRASH EVENT - 30% drop in 1 hour
    crash_start = base_timestamp + (6 * 3600)
    for i in range(6):  # 10-minute intervals during crash
        timestamp = crash_start + (i * 600)
        price *= 0.95  # 5% drop each 10 minutes
        demo_data.append([timestamp * 1000, price])
    
    # Recovery period
    for i in range(12):
        timestamp = crash_start + 3600 + (i * 1800)  # 30-min intervals
        price *= 1.02  # Slow recovery
        demo_data.append([timestamp * 1000, price])
    
    return demo_data

def save_demo_data():
    """Save demo crash data for hackathon presentation"""
    current_data = fetch_sui_current_price()
    demo_data = create_demo_crash_data()
    
    output = {
        "current_price": current_data,
        "demo_crash_data": demo_data,
        "metadata": {
            "description": "SUI price crash simulation data for arbitrage demo",
            "generated_at": datetime.now().isoformat(),
            "data_points": len(demo_data)
        }
    }
    
    with open('/root/.openclaw/workspace/projects/infinite-money-glitch/demo/sui_crash_data.json', 'w') as f:
        json.dump(output, f, indent=2)
    
    print(f"✅ Generated {len(demo_data)} price points for crash simulation")
    print(f"💰 Current SUI price: ${current_data['price']:.5f}")
    print(f"📉 24h change: {current_data['change_24h']:.2f}%")
    return output

if __name__ == "__main__":
    save_demo_data()