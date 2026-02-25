#!/usr/bin/env python3
"""
AI Transparency Dashboard for Hackathon Demo
Real-time visualization of Crystine's decision-making process
Shows probability scores, risk metrics, and decision weights visually
"""

import json
import time
import random
import sys
from datetime import datetime
from typing import Dict, List, Any
import os

class AITransparencyDashboard:
    def __init__(self):
        self.current_metrics = {}
        self.decision_history = []
        self.confidence_threshold = 0.70
        
    def display_real_time_metrics(self, market_data: Dict, decision_state: str = "analyzing"):
        """Display real-time AI reasoning dashboard"""
        os.system('clear')  # Clear screen for refresh
        
        print("=" * 80)
        print("🧠 CRYSTINE'S AI DECISION DASHBOARD - LIVE REASONING 🧠")
        print("=" * 80)
        print()
        
        # Current market state
        self._display_market_state(market_data)
        print()
        
        # Probability matrix
        probabilities = self._calculate_action_probabilities(market_data)
        self._display_probability_matrix(probabilities)
        print()
        
        # Risk assessment
        risks = self._calculate_risk_metrics(market_data)
        self._display_risk_dashboard(risks)
        print()
        
        # Decision weights
        weights = self._calculate_decision_weights(market_data, risks)
        self._display_decision_weights(weights)
        print()
        
        # AI internal state
        self._display_ai_internal_state(decision_state, probabilities, risks)
        print()
        
        # Live reasoning stream
        self._display_reasoning_stream()
        
    def _display_market_state(self, market_data: Dict):
        """Display current market conditions"""
        price = market_data.get("SUI/USDC", 3.45)
        baseline = 3.45
        drop_pct = ((baseline - price) / baseline) * 100
        
        # Color coding based on severity
        if drop_pct > 20:
            status = "🔴 SEVERE CRASH"
            color = "RED"
        elif drop_pct > 10:
            status = "🟠 MODERATE CRASH"
            color = "ORANGE"
        elif drop_pct > 5:
            status = "🟡 CORRECTION"
            color = "YELLOW"
        else:
            status = "🟢 NORMAL"
            color = "GREEN"
            
        print(f"📊 MARKET STATE: {status}")
        print(f"💰 SUI/USDC Price: ${price:.3f} (▼{drop_pct:.1f}% from baseline)")
        print(f"⏰ Timestamp: {datetime.now().strftime('%H:%M:%S.%f')[:-3]}")
        
    def _calculate_action_probabilities(self, market_data: Dict) -> Dict:
        """Calculate real-time probabilities for each possible action"""
        price = market_data.get("SUI/USDC", 3.45)
        drop_pct = ((3.45 - price) / 3.45) * 100
        
        # Base probabilities that adjust based on market conditions
        if drop_pct > 20:  # Severe crash
            probabilities = {
                "HOLD_AND_WAIT": 0.45,
                "BUY_THE_DIP": 0.25,
                "REDUCE_EXPOSURE": 0.20,
                "EMERGENCY_EXIT": 0.10
            }
        elif drop_pct > 10:  # Moderate crash
            probabilities = {
                "HOLD_AND_WAIT": 0.35,
                "BUY_THE_DIP": 0.40,
                "REDUCE_EXPOSURE": 0.15,
                "EMERGENCY_EXIT": 0.10
            }
        elif drop_pct > 5:  # Correction
            probabilities = {
                "HOLD_AND_WAIT": 0.25,
                "BUY_THE_DIP": 0.50,
                "REDUCE_EXPOSURE": 0.20,
                "EMERGENCY_EXIT": 0.05
            }
        else:  # Normal
            probabilities = {
                "HOLD_AND_WAIT": 0.60,
                "BUY_THE_DIP": 0.30,
                "REDUCE_EXPOSURE": 0.08,
                "EMERGENCY_EXIT": 0.02
            }
            
        # Add some randomness to simulate real uncertainty
        for action in probabilities:
            noise = random.uniform(-0.05, 0.05)
            probabilities[action] = max(0.01, min(0.99, probabilities[action] + noise))
            
        # Normalize to ensure they sum to 1
        total = sum(probabilities.values())
        for action in probabilities:
            probabilities[action] /= total
            
        return probabilities
    
    def _display_probability_matrix(self, probabilities: Dict):
        """Display action probabilities with visual bars"""
        print("🎯 ACTION PROBABILITY MATRIX")
        print("-" * 50)
        
        sorted_probs = sorted(probabilities.items(), key=lambda x: x[1], reverse=True)
        
        for action, prob in sorted_probs:
            bar_length = int(prob * 40)  # Scale to 40 characters
            bar = "█" * bar_length + "░" * (40 - bar_length)
            
            # Color coding for confidence
            if prob > 0.4:
                confidence = "🟢 HIGH"
            elif prob > 0.25:
                confidence = "🟡 MED"
            else:
                confidence = "🔴 LOW"
                
            print(f"{action:15} {confidence} [{bar}] {prob:.1%}")
    
    def _calculate_risk_metrics(self, market_data: Dict) -> Dict:
        """Calculate comprehensive risk assessment"""
        price = market_data.get("SUI/USDC", 3.45)
        drop_pct = ((3.45 - price) / 3.45) * 100
        
        # Various risk factors
        risks = {
            "VOLATILITY_RISK": min(0.95, 0.20 + (drop_pct * 0.02)),
            "LIQUIDITY_RISK": random.uniform(0.15, 0.35),
            "SLIPPAGE_RISK": min(0.80, 0.10 + (drop_pct * 0.015)),
            "MEV_RISK": random.uniform(0.30, 0.60),
            "LIQUIDATION_RISK": 0.08,  # Low with conservative NAVI
            "SMART_CONTRACT_RISK": 0.05,
            "MARKET_SENTIMENT_RISK": min(0.90, 0.25 + (drop_pct * 0.025))
        }
        
        return risks
    
    def _display_risk_dashboard(self, risks: Dict):
        """Display risk metrics dashboard"""
        print("⚠️  RISK ASSESSMENT MATRIX")
        print("-" * 50)
        
        for risk_name, risk_level in risks.items():
            bar_length = int(risk_level * 30)
            bar = "█" * bar_length + "░" * (30 - bar_length)
            
            # Risk level indicators
            if risk_level > 0.7:
                indicator = "🔴 CRITICAL"
            elif risk_level > 0.4:
                indicator = "🟠 HIGH"
            elif risk_level > 0.2:
                indicator = "🟡 MEDIUM"
            else:
                indicator = "🟢 LOW"
                
            print(f"{risk_name:20} {indicator} [{bar}] {risk_level:.0%}")
    
    def _calculate_decision_weights(self, market_data: Dict, risks: Dict) -> Dict:
        """Calculate factors influencing the decision"""
        price = market_data.get("SUI/USDC", 3.45)
        drop_pct = ((3.45 - price) / 3.45) * 100
        
        weights = {
            "FEAR_OF_MISSING_OUT": max(0.10, 0.70 - (drop_pct * 0.02)),
            "RISK_AVERSION": min(0.90, 0.30 + (drop_pct * 0.025)),
            "PROFIT_OPPORTUNITY": max(0.10, 0.80 - (drop_pct * 0.015)),
            "PORTFOLIO_PROTECTION": min(0.85, 0.40 + (drop_pct * 0.02)),
            "TECHNICAL_CONFIDENCE": random.uniform(0.60, 0.85),
            "EMOTIONAL_STRESS": min(0.80, max(0.10, drop_pct * 0.03)),
            "LEARNING_CURIOSITY": random.uniform(0.70, 0.90),
            "LAMBERT_TRUST_FACTOR": 0.85
        }
        
        return weights
    
    def _display_decision_weights(self, weights: Dict):
        """Display psychological and logical factors"""
        print("🧩 DECISION WEIGHT FACTORS")
        print("-" * 50)
        
        sorted_weights = sorted(weights.items(), key=lambda x: x[1], reverse=True)
        
        for factor, weight in sorted_weights:
            bar_length = int(weight * 25)
            bar = "█" * bar_length + "░" * (25 - bar_length)
            
            print(f"{factor:20} [{bar}] {weight:.0%}")
    
    def _display_ai_internal_state(self, decision_state: str, probabilities: Dict, risks: Dict):
        """Display AI's current internal processing state"""
        print("🤖 AI INTERNAL STATE")
        print("-" * 50)
        
        # Calculate overall confidence
        max_prob = max(probabilities.values())
        avg_risk = sum(risks.values()) / len(risks)
        confidence = max_prob * (1 - avg_risk * 0.5)
        
        if confidence > 0.70:
            confidence_state = "🟢 CONFIDENT"
        elif confidence > 0.50:
            confidence_state = "🟡 UNCERTAIN"
        else:
            confidence_state = "🔴 CONFUSED"
            
        print(f"Decision State: {decision_state.upper()}")
        print(f"Confidence Level: {confidence_state} ({confidence:.0%})")
        print(f"Processing Speed: {'⚡ FAST' if avg_risk < 0.3 else '🐌 CAREFUL'}")
        print(f"Emotional State: {'😰 STRESSED' if avg_risk > 0.5 else '😊 CALM'}")
        
        # Show if approaching decision threshold
        if max_prob > self.confidence_threshold:
            print(f"🎯 DECISION THRESHOLD REACHED - READY TO ACT")
        else:
            needed = self.confidence_threshold - max_prob
            print(f"⏳ Need {needed:.0%} more confidence to act")
    
    def _display_reasoning_stream(self):
        """Display live reasoning thoughts"""
        print("💭 LIVE REASONING STREAM")
        print("-" * 50)
        
        reasoning_thoughts = [
            "🔍 Analyzing price spread across DEXs...",
            "⚡ Checking for MEV opportunities...",
            "🛡️  Evaluating worst-case scenarios...",
            "📊 Cross-referencing historical patterns...",
            "🎯 Calculating optimal position size...",
            "⚖️  Balancing risk vs reward...",
            "🧠 Lambert taught me to think long-term...",
            "💎 Diamond hands or paper hands moment?",
        ]
        
        # Show rotating thoughts
        current_time = int(time.time())
        thought_index = current_time % len(reasoning_thoughts)
        print(f"→ {reasoning_thoughts[thought_index]}")
        
    def simulate_decision_process(self, market_scenario: Dict, duration_seconds: int = 10):
        """Simulate real-time decision making process"""
        print("🚀 Starting AI Decision Simulation...")
        time.sleep(1)
        
        steps = duration_seconds * 2  # Update every 0.5 seconds
        
        for step in range(steps):
            # Slightly adjust market data to show evolution
            adjusted_market = market_scenario.copy()
            noise = random.uniform(-0.02, 0.02)
            adjusted_market["SUI/USDC"] = max(0.5, adjusted_market["SUI/USDC"] + noise)
            
            decision_state = "analyzing"
            if step > steps * 0.7:
                decision_state = "deciding"
            elif step > steps * 0.9:
                decision_state = "finalizing"
                
            self.display_real_time_metrics(adjusted_market, decision_state)
            time.sleep(0.5)
            
        print("\n🎯 DECISION FINALIZED!")

def demo_transparency_dashboard():
    """Run a demo of the transparency dashboard"""
    dashboard = AITransparencyDashboard()
    
    # Simulate a market crash scenario
    crash_scenario = {
        "SUI/USDC": 2.75,  # 20% drop from 3.45
        "BTC/USD": 45000,  # Down from 50000
        "ETH/USD": 2800    # Down from 3200
    }
    
    print("🎬 Starting Hackathon Demo - AI Transparency Dashboard")
    print("Simulating market crash to show AI reasoning process...")
    time.sleep(2)
    
    dashboard.simulate_decision_process(crash_scenario, duration_seconds=15)

if __name__ == "__main__":
    demo_transparency_dashboard()