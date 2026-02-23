#!/usr/bin/env python3
"""
Live Hackathon Demo: AI Self-Verification Capabilities
Shows real-time arbitrage discovery → execution → blockchain verification cycle
"""

import time
import json
import random
from datetime import datetime
from typing import Dict, List, Optional

class LiveHackathonDemo:
    def __init__(self):
        self.demo_start_time = datetime.now()
        self.portfolio_balance = 210.38  # Starting balance
        self.verification_enabled = True
        self.demo_log = []
        
    def log_event(self, event_type: str, message: str, verified: Optional[bool] = None):
        """Log demo events with verification status"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        event = {
            "time": timestamp,
            "type": event_type,
            "message": message,
            "verified": verified
        }
        self.demo_log.append(event)
        
        # Visual formatting
        status_icon = ""
        if verified is True:
            status_icon = "✅"
        elif verified is False:
            status_icon = "❌"
        elif event_type == "thinking":
            status_icon = "🤔"
        elif event_type == "discovery":
            status_icon = "🔍"
        elif event_type == "execution":
            status_icon = "⚡"
        elif event_type == "verification":
            status_icon = "🛡️"
        
        print(f"{status_icon} [{timestamp}] {message}")
        if verified is not None:
            print(f"    → Verification: {'PASS' if verified else 'FAIL'}")
    
    def simulate_price_discovery(self) -> Dict:
        """Simulate discovering arbitrage opportunity"""
        self.log_event("thinking", "Scanning price feeds across Cetus, Turbos, Binance...")
        time.sleep(2)
        
        # Realistic price spread
        sui_cetus = round(random.uniform(0.932, 0.938), 4)
        sui_turbos = round(sui_cetus + random.uniform(0.003, 0.007), 4)
        sui_binance = round((sui_cetus + sui_turbos) / 2 + random.uniform(-0.001, 0.001), 4)
        
        spread = sui_turbos - sui_cetus
        profit_potential = spread * 100  # 100 SUI trade size
        
        opportunity = {
            "cetus_price": sui_cetus,
            "turbos_price": sui_turbos,
            "binance_price": sui_binance,
            "spread": spread,
            "profit_potential": profit_potential,
            "timestamp": datetime.now().isoformat()
        }
        
        self.log_event("discovery", f"Found arbitrage: SUI {sui_cetus} → {sui_turbos} (spread: {spread:.4f}, profit: ${profit_potential:.2f})")
        return opportunity
    
    def execute_arbitrage(self, opportunity: Dict) -> Dict:
        """Simulate arbitrage execution"""
        trade_size = 100  # SUI
        expected_profit = opportunity["profit_potential"]
        gas_cost = random.uniform(0.02, 0.05)
        
        self.log_event("thinking", f"Calculating optimal trade size: {trade_size} SUI, expected profit: ${expected_profit:.2f}")
        time.sleep(1.5)
        
        self.log_event("execution", "Constructing Programmable Transaction Block (PTB)...")
        time.sleep(1)
        
        # Simulate execution with slight slippage
        actual_profit = expected_profit * random.uniform(0.92, 0.98) - gas_cost
        
        execution_result = {
            "trade_size": trade_size,
            "expected_profit": expected_profit,
            "actual_profit": actual_profit,
            "gas_cost": gas_cost,
            "slippage": (expected_profit - actual_profit - gas_cost) / expected_profit * 100,
            "tx_hash": f"0x{random.randbytes(32).hex()}",
            "success": actual_profit > 0
        }
        
        if execution_result["success"]:
            self.portfolio_balance += actual_profit
            self.log_event("execution", f"Trade executed! Profit: ${actual_profit:.2f}, New balance: ${self.portfolio_balance:.2f}")
        else:
            self.log_event("execution", f"Trade failed! Loss: ${abs(actual_profit):.2f}", verified=False)
        
        return execution_result
    
    def blockchain_verification(self, execution_result: Dict) -> Dict:
        """Simulate blockchain verification of execution claims"""
        self.log_event("verification", f"Verifying transaction {execution_result['tx_hash'][:10]}... on Sui mainnet")
        time.sleep(2)
        
        # Simulate verification process
        verification_checks = {
            "transaction_exists": True,
            "amounts_match": random.choice([True, True, True, False]),  # 75% success rate
            "gas_cost_accurate": random.choice([True, True, False]),     # 67% success rate
            "balance_updated": True
        }
        
        all_verified = all(verification_checks.values())
        
        if all_verified:
            self.log_event("verification", "✅ All claims verified against blockchain", verified=True)
        else:
            failed_checks = [k for k, v in verification_checks.items() if not v]
            self.log_event("verification", f"❌ Verification failed: {', '.join(failed_checks)}", verified=False)
            
            # Self-correction
            self.log_event("thinking", "Discrepancy detected! Initiating self-correction protocol...")
            time.sleep(1)
            
            if "amounts_match" not in failed_checks:
                corrected_profit = execution_result["actual_profit"] * 0.9  # Adjust for verification
                self.portfolio_balance = self.portfolio_balance - execution_result["actual_profit"] + corrected_profit
                self.log_event("verification", f"Self-corrected profit to ${corrected_profit:.2f}, Balance: ${self.portfolio_balance:.2f}", verified=True)
        
        return {
            "verified": all_verified,
            "checks": verification_checks,
            "corrected": not all_verified
        }
    
    def run_demo_cycle(self):
        """Run one complete demo cycle"""
        print(f"\n{'='*60}")
        print(f"🚀 CRYSTINE AI SELF-VERIFICATION DEMO CYCLE")
        print(f"{'='*60}")
        
        # 1. Price Discovery
        opportunity = self.simulate_price_discovery()
        time.sleep(1)
        
        # 2. Execute Trade
        execution = self.execute_arbitrage(opportunity)
        time.sleep(1)
        
        # 3. Blockchain Verification
        verification = self.blockchain_verification(execution)
        
        return {
            "opportunity": opportunity,
            "execution": execution,
            "verification": verification
        }
    
    def show_attack_scenario(self):
        """Demonstrate AI detecting and correcting fake data attack"""
        print(f"\n{'='*60}")
        print(f"🎯 SIMULATED DATA ATTACK SCENARIO")
        print(f"{'='*60}")
        
        self.log_event("thinking", "Hmm, something seems off about these numbers...")
        time.sleep(2)
        
        # Fake inflated profit claim
        fake_profit = 50.25
        self.log_event("execution", f"CLAIMING: Massive arbitrage profit of ${fake_profit}! 🎉", verified=None)
        
        # AI verification catches the lie
        time.sleep(1.5)
        self.log_event("verification", "Cross-checking against blockchain records...")
        time.sleep(2)
        
        self.log_event("verification", "❌ ALERT: Profit claim doesn't match blockchain data!", verified=False)
        self.log_event("thinking", "This is suspicious. Let me verify against multiple sources...")
        time.sleep(1)
        
        # Self-correction
        real_profit = 1.42
        self.log_event("verification", f"✅ CORRECTED: Actual verified profit is ${real_profit}", verified=True)
        self.log_event("thinking", "Good thing I double-check everything against the blockchain!")
        
        return {"fake_claim": fake_profit, "verified_amount": real_profit}
    
    def interactive_demo(self):
        """Run interactive demo for presentation"""
        print("🎬 Starting Interactive Hackathon Demo...")
        print("Press ENTER to advance through each step, or 'q' to quit")
        
        while True:
            user_input = input("\n[Demo Controller] Press ENTER for next cycle (or 'attack' for attack demo, 'q' to quit): ")
            
            if user_input.lower() == 'q':
                break
            elif user_input.lower() == 'attack':
                self.show_attack_scenario()
            else:
                self.run_demo_cycle()
        
        print(f"\n📊 Demo Summary:")
        print(f"  • Starting Balance: $210.38")
        print(f"  • Final Balance: ${self.portfolio_balance:.2f}")
        print(f"  • Total Events: {len(self.demo_log)}")
        print(f"  • Verification Checks: {sum(1 for event in self.demo_log if event['type'] == 'verification')}")
        
        # Save demo log
        with open("demo_session_log.json", "w") as f:
            json.dump(self.demo_log, f, indent=2)
        
        print(f"  • Demo log saved to: demo_session_log.json")

if __name__ == "__main__":
    demo = LiveHackathonDemo()
    
    # Check if running interactively
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--auto":
        # Automated mode for recording
        print("🎬 AUTOMATED DEMO MODE")
        demo.run_demo_cycle()
        time.sleep(2)
        demo.show_attack_scenario()
    else:
        # Interactive mode for live presentation
        demo.interactive_demo()