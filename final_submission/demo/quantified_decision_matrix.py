#!/usr/bin/env python3
"""
Quantified Decision Matrix Display for Demo
Real-time risk metrics visualization instead of just thinking indicators
Shows numerical risk scores, confidence levels, and decision thresholds
"""

import json
import time
import sys
from datetime import datetime
from typing import Dict, List, Any
from dataclasses import dataclass
import os

@dataclass
class RiskMetrics:
    """Quantified risk metrics with thresholds"""
    liquidity_risk: float      # 0.0-1.0 
    volatility_risk: float     # 0.0-1.0
    liquidation_risk: float    # 0.0-1.0  
    mev_risk: float           # 0.0-1.0
    gas_risk: float           # 0.0-1.0
    overall_score: float      # Computed aggregate
    
    @property
    def risk_level(self) -> str:
        if self.overall_score >= 0.7:
            return "EXTREME"
        elif self.overall_score >= 0.5: 
            return "HIGH"
        elif self.overall_score >= 0.3:
            return "MODERATE" 
        else:
            return "LOW"

@dataclass 
class DecisionMatrix:
    """Complete quantified decision matrix"""
    timestamp: str
    market_price: float
    price_drop_pct: float
    risk_metrics: RiskMetrics
    confidence_score: float
    fund_allocation_usd: float
    fund_allocation_pct: float
    profit_potential: float
    decision: str
    threshold_crossed: bool

class QuantifiedDecisionDisplay:
    """Real-time quantified decision matrix display"""
    
    def __init__(self):
        self.confidence_threshold = 0.70
        self.profit_threshold = 0.005  # 0.5% minimum spread
        self.risk_threshold = 0.35     # Above this is high risk
        
    def display_live_metrics(self, decision_matrix: DecisionMatrix):
        """Display real-time quantified metrics in structured format"""
        
        print("\n" + "="*80)
        print("🎯 CRYSTINE QUANTIFIED DECISION MATRIX - LIVE")
        print("="*80)
        
        # Market State Section
        print(f"📊 MARKET STATE                    │ 🕒 {decision_matrix.timestamp}")
        print(f"   Price: ${decision_matrix.market_price:.4f}    │ Drop: {decision_matrix.price_drop_pct:.2f}%")
        print("-"*80)
        
        # Risk Metrics Section with Color Coding
        print("⚠️  RISK METRICS MATRIX")
        risk = decision_matrix.risk_metrics
        
        self._print_risk_bar("Liquidity Risk", risk.liquidity_risk, 0.4)
        self._print_risk_bar("Volatility Risk", risk.volatility_risk, 0.5)  
        self._print_risk_bar("Liquidation Risk", risk.liquidation_risk, 0.2)
        self._print_risk_bar("MEV Competition", risk.mev_risk, 0.6)
        self._print_risk_bar("Gas Spike Risk", risk.gas_risk, 0.3)
        
        print("-"*80)
        print(f"🎲 OVERALL RISK: {risk.overall_score:.3f} ({risk.risk_level})")
        self._print_threshold_status("Risk Threshold", risk.overall_score, self.risk_threshold, invert=True)
        
        print("-"*80)
        
        # Decision Confidence Section  
        print("🧠 DECISION CONFIDENCE")
        confidence_color = "🟢" if decision_matrix.confidence_score >= self.confidence_threshold else "🔴"
        print(f"   Confidence Score: {confidence_color} {decision_matrix.confidence_score:.3f}")
        self._print_threshold_status("Confidence Threshold", decision_matrix.confidence_score, self.confidence_threshold)
        
        print("-"*80)
        
        # Fund Allocation Section
        print("💰 FUND ALLOCATION MATRIX")
        print(f"   Allocation Amount: ${decision_matrix.fund_allocation_usd:.0f}")
        print(f"   Allocation %: {decision_matrix.fund_allocation_pct:.1%}")
        print(f"   Capital Utilization: {self._get_utilization_level(decision_matrix.fund_allocation_pct)}")
        
        print("-"*80)
        
        # Profit Analysis Section  
        print("📈 PROFIT ANALYSIS")
        profit_color = "🟢" if decision_matrix.profit_potential >= self.profit_threshold else "🔴"
        print(f"   Profit Potential: {profit_color} {decision_matrix.profit_potential:.4f} ({decision_matrix.profit_potential*100:.3f}%)")
        self._print_threshold_status("Profit Threshold", decision_matrix.profit_potential, self.profit_threshold)
        
        print("-"*80)
        
        # Final Decision Section
        decision_emoji = "✅" if decision_matrix.decision.startswith("EXECUTE") else "❌"
        threshold_status = "🟢 PASSED" if decision_matrix.threshold_crossed else "🔴 FAILED"
        
        print("🎯 FINAL DECISION")
        print(f"   Decision: {decision_emoji} {decision_matrix.decision}")  
        print(f"   Threshold Status: {threshold_status}")
        print(f"   Execution Ready: {'YES' if decision_matrix.threshold_crossed else 'NO'}")
        
        print("="*80)
        
    def _print_risk_bar(self, label: str, value: float, warning_threshold: float):
        """Print risk metric with visual bar"""
        bar_length = 20
        filled_length = int(bar_length * value)
        bar = "█" * filled_length + "░" * (bar_length - filled_length)
        
        # Color coding
        if value >= warning_threshold:
            color = "🔴"
        elif value >= warning_threshold * 0.7:
            color = "🟡" 
        else:
            color = "🟢"
            
        print(f"   {label:<15}: {color} {bar} {value:.3f}")
        
    def _print_threshold_status(self, label: str, value: float, threshold: float, invert: bool = False):
        """Print threshold comparison with pass/fail status"""
        if invert:  # For risk - lower is better
            passed = value <= threshold
            comparison = "≤" 
        else:       # For confidence/profit - higher is better  
            passed = value >= threshold
            comparison = "≥"
            
        status = "🟢 PASS" if passed else "🔴 FAIL"  
        print(f"   {label}: {value:.3f} {comparison} {threshold:.3f} {status}")
        
    def _get_utilization_level(self, allocation_pct: float) -> str:
        """Get capital utilization level description"""
        if allocation_pct >= 0.4:
            return "🔥 AGGRESSIVE"
        elif allocation_pct >= 0.25:
            return "⚖️ MODERATE"
        elif allocation_pct >= 0.15:
            return "🛡️ CONSERVATIVE"  
        else:
            return "😴 MINIMAL"

def create_decision_matrix_from_crash_data(crash_point: Dict) -> DecisionMatrix:
    """Convert crash data point to quantified decision matrix"""
    
    # Extract prices
    sui_price = crash_point["prices"]["SUI/USDC"]
    baseline_price = 3.45
    price_drop = (baseline_price - sui_price) / baseline_price * 100
    
    # Calculate risk metrics
    volatility = min(abs(price_drop) / 20.0, 1.0)  # Normalize to crash severity
    liquidity_risk = 0.15 + (volatility * 0.25)   # Higher volatility = less liquidity
    volatility_risk = volatility
    liquidation_risk = 0.08  # Fixed for NAVI positions
    mev_risk = 0.3 + (volatility * 0.4)          # More volatility = more MEV bots
    gas_risk = 0.1 + (volatility * 0.2)          # Network congestion
    
    risk_metrics = RiskMetrics(
        liquidity_risk=min(liquidity_risk, 1.0),
        volatility_risk=min(volatility_risk, 1.0), 
        liquidation_risk=liquidation_risk,
        mev_risk=min(mev_risk, 1.0),
        gas_risk=min(gas_risk, 1.0),
        overall_score=min((liquidity_risk + volatility_risk + liquidation_risk + mev_risk + gas_risk) / 5, 1.0)
    )
    
    # Calculate confidence based on risk
    base_confidence = 0.75
    confidence_score = max(base_confidence - (risk_metrics.overall_score * 0.4), 0.1)
    
    # Calculate fund allocation based on risk
    if risk_metrics.overall_score > 0.5:
        allocation_pct = 0.1   # 10% - very conservative
    elif risk_metrics.overall_score > 0.35:
        allocation_pct = 0.2   # 20% - conservative  
    elif risk_metrics.overall_score > 0.25:
        allocation_pct = 0.3   # 30% - moderate
    else:
        allocation_pct = 0.4   # 40% - opportunistic
        
    available_capital = 41.0  # $41 liquid capital
    allocation_usd = available_capital * allocation_pct
    
    # Calculate profit potential from spread
    if "arbitrage_spread" in crash_point:
        profit_potential = crash_point["arbitrage_spread"] / 100  # Convert from %
    else:
        # Estimate spread based on volatility
        profit_potential = min(volatility_risk * 0.02, 0.05)  # 0-5% max spread
        
    # Make decision
    confidence_threshold = 0.70
    profit_threshold = 0.005
    risk_threshold = 0.35
    
    thresholds_passed = (
        confidence_score >= confidence_threshold and 
        profit_potential >= profit_threshold and
        risk_metrics.overall_score <= risk_threshold
    )
    
    if thresholds_passed and confidence_score >= 0.75:
        decision = "EXECUTE_FULL"
    elif confidence_score >= 0.60 and profit_potential >= profit_threshold:  
        decision = "EXECUTE_REDUCED"
    else:
        decision = "ABORT_TRADE"
        
    return DecisionMatrix(
        timestamp=crash_point.get("timestamp", datetime.now().isoformat()),
        market_price=sui_price,
        price_drop_pct=price_drop,
        risk_metrics=risk_metrics,
        confidence_score=confidence_score,
        fund_allocation_usd=allocation_usd,
        fund_allocation_pct=allocation_pct, 
        profit_potential=profit_potential,
        decision=decision,
        threshold_crossed=thresholds_passed
    )

def demo_quantified_decision_matrix():
    """Demo the quantified decision matrix with sample data"""
    
    display = QuantifiedDecisionDisplay()
    
    print("🚀 QUANTIFIED DECISION MATRIX DEMO")
    print("Real-time risk metrics visualization system\n")
    
    # Load sample crash data
    crash_file = "/root/.openclaw/workspace/projects/infinite-money-glitch/demo/market_crash_simulation.json"
    
    if not os.path.exists(crash_file):
        # Create sample data if file doesn't exist
        sample_scenarios = [
            {
                "timestamp": datetime.now().isoformat(),
                "phase": "crash",
                "prices": {"SUI/USDC": 2.85, "SUI/USDT": 2.87}, 
                "arbitrage_spread": 0.7  # 0.7% spread
            },
            {
                "timestamp": datetime.now().isoformat(), 
                "phase": "crash",
                "prices": {"SUI/USDC": 3.12, "SUI/USDT": 3.15},
                "arbitrage_spread": 0.96  # 0.96% spread  
            },
            {
                "timestamp": datetime.now().isoformat(),
                "phase": "crash", 
                "prices": {"SUI/USDC": 3.31, "SUI/USDT": 3.33},
                "arbitrage_spread": 0.6  # 0.6% spread
            }
        ]
    else:
        with open(crash_file, 'r') as f:
            crash_data = json.load(f)
            sample_scenarios = [point for point in crash_data["timeline"] if point["phase"] == "crash"][:3]
    
    # Run decision matrix demo for each scenario
    for i, scenario in enumerate(sample_scenarios):
        print(f"\n{'🎬 SCENARIO ' + str(i+1) + ' ':=^80}")
        
        # Create quantified decision matrix
        decision_matrix = create_decision_matrix_from_crash_data(scenario)
        
        # Display live metrics
        display.display_live_metrics(decision_matrix)
        
        # Simulate real-time processing delay
        if i < len(sample_scenarios) - 1:
            print("\n⏱️  Processing next scenario in 3 seconds...")
            time.sleep(3)
            print("\033[2J\033[H")  # Clear screen
    
    print(f"\n✅ Quantified decision matrix demo complete!")
    print("💡 Key Features:")
    print("   • Real-time risk metrics (not just thinking indicators)")
    print("   • Numerical thresholds with pass/fail status") 
    print("   • Visual progress bars for risk levels")
    print("   • Structured decision matrix format")
    print("   • Quantified confidence scoring")

def export_decision_matrices_to_json(scenarios: List[Dict]) -> str:
    """Export decision matrices to JSON for analysis"""
    
    matrices = []
    for scenario in scenarios:
        matrix = create_decision_matrix_from_crash_data(scenario)
        matrices.append({
            "timestamp": matrix.timestamp,
            "market_price": matrix.market_price,
            "price_drop_pct": matrix.price_drop_pct,
            "risk_metrics": {
                "liquidity_risk": matrix.risk_metrics.liquidity_risk,
                "volatility_risk": matrix.risk_metrics.volatility_risk,
                "liquidation_risk": matrix.risk_metrics.liquidation_risk,
                "mev_risk": matrix.risk_metrics.mev_risk,
                "gas_risk": matrix.risk_metrics.gas_risk,
                "overall_score": matrix.risk_metrics.overall_score,
                "risk_level": matrix.risk_metrics.risk_level
            },
            "confidence_score": matrix.confidence_score,
            "fund_allocation_usd": matrix.fund_allocation_usd,
            "fund_allocation_pct": matrix.fund_allocation_pct,
            "profit_potential": matrix.profit_potential,
            "decision": matrix.decision,
            "threshold_crossed": matrix.threshold_crossed
        })
    
    output_file = "/root/.openclaw/workspace/projects/infinite-money-glitch/demo/quantified_decision_matrices.json"
    
    with open(output_file, 'w') as f:
        json.dump({
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "total_matrices": len(matrices),
                "description": "Quantified decision matrices for hackathon demo"
            },
            "decision_matrices": matrices
        }, f, indent=2)
    
    return output_file

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--export":
        # Export mode - generate JSON data
        print("📁 Exporting quantified decision matrices...")
        
        # Load crash data
        crash_file = "/root/.openclaw/workspace/projects/infinite-money-glitch/demo/market_crash_simulation.json"
        if os.path.exists(crash_file):
            with open(crash_file, 'r') as f:
                crash_data = json.load(f)
                scenarios = [point for point in crash_data["timeline"] if point["phase"] == "crash"]
        else:
            # Use sample data
            scenarios = [
                {
                    "timestamp": datetime.now().isoformat(),
                    "phase": "crash",
                    "prices": {"SUI/USDC": 2.85, "SUI/USDT": 2.87},
                    "arbitrage_spread": 0.7
                }
            ]
        
        output_file = export_decision_matrices_to_json(scenarios)
        print(f"✅ Exported to: {output_file}")
        
    else:
        # Demo mode
        demo_quantified_decision_matrix()