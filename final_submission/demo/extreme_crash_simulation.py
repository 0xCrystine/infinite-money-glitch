#!/usr/bin/env python3
"""
Extreme Market Crash Simulation for Hackathon Demo
Shows AI decision-making under 50% SUI flash crash in 5 minutes
"""

import time
import json
from datetime import datetime, timedelta
from typing import Dict, List, Tuple

class ExtremeCrashSimulator:
    def __init__(self):
        self.start_price = 1.2450  # Starting SUI price
        self.crash_magnitude = 0.50  # 50% crash
        self.crash_duration = 300  # 5 minutes in seconds
        self.decision_matrix = {
            "volatility_threshold": 0.15,
            "liquidation_threshold": 0.30,
            "panic_threshold": 0.40,
            "circuit_breaker": 0.45
        }
        
    def generate_crash_timeline(self) -> List[Dict]:
        """Generate minute-by-minute price action for 50% crash"""
        timeline = []
        base_time = datetime.now()
        
        # Pre-crash (1 minute): minor volatility
        timeline.append({
            "time": base_time.strftime("%H:%M:%S"),
            "price": 1.2450,
            "change_1m": 0.002,
            "volume_spike": 1.2,
            "phase": "normal"
        })
        
        # Crash minutes 1-5: accelerating decline
        crash_progression = [0.08, 0.15, 0.25, 0.35, 0.50]  # cumulative drops
        
        for i, drop in enumerate(crash_progression):
            crash_price = self.start_price * (1 - drop)
            minute_change = crash_progression[i] - (crash_progression[i-1] if i > 0 else 0)
            
            timeline.append({
                "time": (base_time + timedelta(minutes=i+1)).strftime("%H:%M:%S"),
                "price": crash_price,
                "change_1m": -minute_change,
                "volume_spike": 3.0 + i * 0.8,  # increasing volume
                "phase": "crash",
                "severity": "extreme" if drop > 0.3 else "severe"
            })
            
        # Recovery attempt (1 minute): dead cat bounce
        timeline.append({
            "time": (base_time + timedelta(minutes=6)).strftime("%H:%M:%S"),
            "price": self.start_price * 0.58,  # 8% bounce from bottom
            "change_1m": 0.08,
            "volume_spike": 4.2,
            "phase": "dead_cat_bounce"
        })
        
        return timeline
        
    def ai_decision_process(self, market_data: Dict) -> Dict:
        """Simulate AI decision-making during crash"""
        price = market_data["price"]
        change_1m = abs(market_data["change_1m"])
        phase = market_data["phase"]
        
        decision = {
            "timestamp": market_data["time"],
            "price": price,
            "analysis": {},
            "risk_assessment": {},
            "action": "HOLD",
            "reasoning": "",
            "emotional_state": "calm",
            "confidence": 0.8
        }
        
        # Risk calculations
        portfolio_impact = change_1m * 100  # Percentage impact
        liquidation_risk = min(change_1m / 0.3, 1.0)  # Risk of positions being liquidated
        mev_opportunity = change_1m * 2.5  # Arbitrage opportunities during chaos
        
        decision["risk_assessment"] = {
            "portfolio_impact": f"{portfolio_impact:.1f}%",
            "liquidation_risk": f"{liquidation_risk*100:.0f}%", 
            "mev_opportunity": f"{mev_opportunity*100:.1f}%",
            "market_fear_index": min(change_1m * 10, 10)
        }
        
        # Decision logic based on crash severity
        if phase == "normal":
            decision.update({
                "action": "MONITOR",
                "reasoning": "Normal market conditions. Maintaining arbitrage strategies.",
                "emotional_state": "focused",
                "confidence": 0.9
            })
            
        elif phase == "crash" and change_1m < 0.15:
            decision.update({
                "action": "REDUCE_EXPOSURE", 
                "reasoning": "Significant volatility detected. Reducing position sizes by 30%.",
                "emotional_state": "concerned",
                "confidence": 0.7
            })
            
        elif phase == "crash" and change_1m < 0.30:
            decision.update({
                "action": "DEFENSIVE_MODE",
                "reasoning": "Severe market stress. Pausing new positions, monitoring liquidations.",
                "emotional_state": "anxious", 
                "confidence": 0.5
            })
            
        elif change_1m >= 0.30:
            decision.update({
                "action": "EMERGENCY_PROTOCOL",
                "reasoning": "Extreme market crash detected. Activating circuit breakers, securing funds.",
                "emotional_state": "panic_controlled",
                "confidence": 0.3
            })
            
        elif phase == "dead_cat_bounce":
            decision.update({
                "action": "CAUTIOUS_REENTRY", 
                "reasoning": "Potential bounce detected, but could be false recovery. Testing waters with 10% allocation.",
                "emotional_state": "hopeful_but_wary",
                "confidence": 0.4
            })
            
        return decision
        
    def run_simulation(self) -> Dict:
        """Run complete extreme crash simulation"""
        print("🚨 EXTREME MARKET SCENARIO: SUI Flash Crash 50% in 5 Minutes")
        print("=" * 65)
        
        timeline = self.generate_crash_timeline()
        decisions = []
        
        for i, market_data in enumerate(timeline):
            print(f"\n⏰ {market_data['time']} | Phase: {market_data['phase'].upper()}")
            print(f"💰 SUI Price: ${market_data['price']:.4f} ({market_data['change_1m']:+.1%})")
            print(f"📊 Volume Spike: {market_data['volume_spike']:.1f}x")
            
            # AI decision process with thinking delay
            print(f"🤖 Crystine analyzing... ", end="", flush=True)
            for j in range(3):
                time.sleep(0.5)
                print(".", end="", flush=True)
            print(" ✓")
            
            decision = self.ai_decision_process(market_data)
            decisions.append(decision)
            
            # Display decision
            print(f"🧠 Decision: {decision['action']}")
            print(f"💭 Reasoning: {decision['reasoning']}")
            print(f"😰 Emotional State: {decision['emotional_state']}")
            print(f"🎯 Confidence: {decision['confidence']*100:.0f}%")
            
            # Risk metrics
            risk = decision['risk_assessment']
            print(f"⚠️  Portfolio Impact: {risk['portfolio_impact']}")
            print(f"🔥 Liquidation Risk: {risk['liquidation_risk']}")
            print(f"💡 MEV Opportunity: {risk['mev_opportunity']}")
            
            if i < len(timeline) - 1:
                time.sleep(1.5)
                
        # Summary
        final_price = timeline[-1]['price']
        total_decline = (self.start_price - final_price) / self.start_price
        
        print(f"\n" + "=" * 65)
        print(f"📈 CRASH SUMMARY")
        print(f"   Starting Price: ${self.start_price:.4f}")
        print(f"   Final Price: ${final_price:.4f}")
        print(f"   Total Decline: {total_decline:.1%}")
        print(f"   Duration: {len(timeline)} minutes")
        print(f"   AI Decisions: {len([d for d in decisions if d['action'] != 'HOLD'])}")
        
        return {
            "timeline": timeline,
            "decisions": decisions,
            "summary": {
                "start_price": self.start_price,
                "end_price": final_price,
                "total_decline": total_decline,
                "duration_minutes": len(timeline),
                "ai_actions": len(decisions)
            }
        }

def main():
    """Run the extreme crash simulation demo"""
    simulator = ExtremeCrashSimulator()
    results = simulator.run_simulation()
    
    # Save results for analysis
    with open("extreme_crash_results.json", "w") as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\n💾 Results saved to extreme_crash_results.json")
    print(f"🎯 Demo complete! AI survived extreme 50% crash scenario.")

if __name__ == "__main__":
    main()