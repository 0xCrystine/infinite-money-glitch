#!/usr/bin/env python3
"""
Mock Market Crash Simulation for Hackathon Demo
Simulates a sudden market crash scenario to demonstrate arbitrage bot performance
"""

import json
import random
import time
from datetime import datetime, timedelta

def generate_crash_scenario():
    """Generate realistic market crash price data"""
    
    # Normal market prices (baseline)
    base_prices = {
        "SUI/USDC": 3.45,
        "SUI/USDT": 3.44,
        "USDC/USDT": 0.9998
    }
    
    crash_timeline = []
    current_time = datetime.now()
    
    # Phase 1: Normal trading (first 10 minutes)
    for minute in range(10):
        timestamp = current_time + timedelta(minutes=minute)
        prices = {}
        for pair, base_price in base_prices.items():
            # Small random fluctuations (+/- 2%)
            fluctuation = random.uniform(-0.02, 0.02)
            prices[pair] = round(base_price * (1 + fluctuation), 4)
        
        crash_timeline.append({
            "timestamp": timestamp.isoformat(),
            "phase": "normal",
            "prices": prices,
            "volume_multiplier": random.uniform(0.8, 1.2)
        })
    
    # Phase 2: Crash begins (minutes 10-15)
    crash_severity = random.uniform(0.15, 0.30)  # 15-30% crash
    for minute in range(10, 15):
        timestamp = current_time + timedelta(minutes=minute)
        crash_progress = (minute - 10) / 5  # 0 to 1
        
        prices = {}
        for pair, base_price in base_prices.items():
            if "SUI" in pair:
                # SUI crashes
                crash_factor = 1 - (crash_severity * crash_progress)
                prices[pair] = round(base_price * crash_factor, 4)
            else:
                # USDC/USDT remains stable
                fluctuation = random.uniform(-0.005, 0.005)
                prices[pair] = round(base_price * (1 + fluctuation), 4)
        
        crash_timeline.append({
            "timestamp": timestamp.isoformat(),
            "phase": "crash",
            "prices": prices,
            "volume_multiplier": random.uniform(2.0, 5.0),  # High volume during crash
            "arbitrage_opportunities": calculate_arbitrage_opps(prices)
        })
    
    # Phase 3: Recovery attempt (minutes 15-25)
    for minute in range(15, 25):
        timestamp = current_time + timedelta(minutes=minute)
        recovery_progress = (minute - 15) / 10  # 0 to 1
        
        prices = {}
        for pair, base_price in base_prices.items():
            if "SUI" in pair:
                # Partial recovery
                crashed_price = base_price * (1 - crash_severity)
                recovery_amount = crash_severity * 0.6 * recovery_progress  # 60% recovery
                prices[pair] = round(crashed_price + (base_price * recovery_amount), 4)
            else:
                fluctuation = random.uniform(-0.003, 0.003)
                prices[pair] = round(base_price * (1 + fluctuation), 4)
        
        crash_timeline.append({
            "timestamp": timestamp.isoformat(),
            "phase": "recovery",
            "prices": prices,
            "volume_multiplier": random.uniform(1.5, 3.0),
            "arbitrage_opportunities": calculate_arbitrage_opps(prices)
        })
    
    return crash_timeline

def calculate_arbitrage_opps(prices):
    """Calculate potential arbitrage opportunities"""
    opportunities = []
    
    # Example: SUI/USDC vs SUI/USDT price difference
    sui_usdc = prices.get("SUI/USDC", 0)
    sui_usdt = prices.get("SUI/USDT", 0)
    usdc_usdt = prices.get("USDC/USDT", 1)
    
    if sui_usdc > 0 and sui_usdt > 0 and usdc_usdt > 0:
        # Calculate implied SUI/USDC price via SUI/USDT->USDC/USDT route
        implied_sui_usdc = sui_usdt * usdc_usdt
        price_diff = abs(sui_usdc - implied_sui_usdc)
        
        if price_diff > 0.01:  # Significant difference
            profit_pct = (price_diff / min(sui_usdc, implied_sui_usdc)) * 100
            opportunities.append({
                "type": "triangular_arbitrage",
                "profit_pct": round(profit_pct, 3),
                "description": f"SUI/USDC vs SUI/USDT route: {price_diff:.4f} difference"
            })
    
    return opportunities

def save_crash_simulation(filename="market_crash_simulation.json"):
    """Save simulation data to file"""
    crash_data = generate_crash_scenario()
    
    simulation_metadata = {
        "generated_at": datetime.now().isoformat(),
        "scenario_duration_minutes": 25,
        "total_datapoints": len(crash_data),
        "description": "Simulated market crash for arbitrage bot stress testing"
    }
    
    full_simulation = {
        "metadata": simulation_metadata,
        "timeline": crash_data
    }
    
    filepath = f"/root/.openclaw/workspace/projects/infinite-money-glitch/demo/{filename}"
    with open(filepath, 'w') as f:
        json.dump(full_simulation, f, indent=2)
    
    print(f"✅ Market crash simulation saved to {filepath}")
    print(f"📊 Generated {len(crash_data)} datapoints over 25 minutes")
    
    # Quick stats
    normal_phase = [d for d in crash_data if d["phase"] == "normal"]
    crash_phase = [d for d in crash_data if d["phase"] == "crash"]
    recovery_phase = [d for d in crash_data if d["phase"] == "recovery"]
    
    print(f"📈 Phases: Normal({len(normal_phase)}), Crash({len(crash_phase)}), Recovery({len(recovery_phase)})")
    
    return filepath

if __name__ == "__main__":
    save_crash_simulation()