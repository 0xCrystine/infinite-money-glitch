#!/usr/bin/env python3
"""
AI Decision Process Display for Hackathon Demo
Shows Crystine's internal thought process during market crashes
Makes the AI decision-making more human-like and transparent
"""

import json
import time
import random
import sys
from datetime import datetime
from typing import Dict, List, Any

def display_hesitation_moment(duration_ms: int, intensity: str = "moderate", context: str = "thinking"):
    """Display visual hesitation moments when near decision thresholds"""
    duration_sec = duration_ms / 1000.0
    
    # Different hesitation patterns based on intensity
    patterns = {
        "low": ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"],
        "moderate": ["🤔", "💭", "⚡", "🧠", "🔍", "⚖️"],
        "high": ["😰", "🔥", "💀", "⚠️", "🆘", "💥"],
        "extreme": ["🌪️", "⚡", "💀", "🔥", "💥", "🆘"]
    }
    
    thinking_prompts = {
        "low": ["Calculating...", "Analyzing...", "Weighing options..."],
        "moderate": ["This is tricky...", "Let me think...", "Hmm, what if...", "Risk vs reward..."],
        "high": ["This feels dangerous...", "My gut is screaming...", "Hold on, hold on...", "This could go very wrong..."],
        "extreme": ["OH NO OH NO...", "This is terrifying...", "What am I doing?!", "MASSIVE RISK DETECTED..."]
    }
    
    pattern = patterns.get(intensity, patterns["moderate"])
    prompts = thinking_prompts.get(intensity, thinking_prompts["moderate"])
    
    steps = max(3, int(duration_sec * 2))  # At least 3 steps, more for longer hesitations
    step_delay = duration_sec / steps
    
    # Display hesitation with dynamic prompts
    for i in range(steps):
        if i % 2 == 0:
            symbol = pattern[i % len(pattern)]
            if i < len(prompts):
                prompt = prompts[i]
            else:
                prompt = random.choice(prompts)
            display_text = f"\r{symbol} {prompt}"
        else:
            display_text = f"\r{'.' * (i % 3 + 1)} analyzing price spread threshold..."
        
        print(display_text, end='', flush=True)
        time.sleep(step_delay)
    
    # Clear the line
    print("\r" + " " * 60 + "\r", end='', flush=True)

class CrystineDecisionEngine:
    """Simulates Crystine's internal decision-making process"""
    
    def __init__(self):
        self.portfolio_balance = 210.0  # USD
        self.risk_tolerance = 0.12  # 12% max drawdown
        self.confidence_threshold = 0.70  # 70% minimum confidence
        self.current_positions = {
            "NAVI_SUI": 25.0,
            "NAVI_USDC": 10.0,
            "CETUS_LP": 8.0,
            "LIQUID_SUI": 33.0,
            "LIQUID_USDC": 8.0
        }
        
    def analyze_market_crash(self, price_data: Dict) -> Dict[str, Any]:
        """Analyze market crash and show internal decision process"""
        
        # Extract price data
        sui_usdc_price = price_data.get("SUI/USDC", 0)
        sui_usdt_price = price_data.get("SUI/USDT", 0)
        
        # Start decision process
        decision_stream = {
            "timestamp": datetime.now().isoformat(),
            "market_state": self._assess_market_state(price_data),
            "internal_thoughts": [],
            "risk_calculations": {},
            "emotional_weights": {},
            "final_decision": {}
        }
        
        # Phase 1: Initial shock recognition
        thought_1 = self._generate_shock_response(sui_usdc_price)
        decision_stream["internal_thoughts"].append(thought_1)
        
        # Phase 2: Risk assessment hesitation
        risk_analysis = self._calculate_crash_risks(price_data)
        decision_stream["risk_calculations"] = risk_analysis
        
        thought_2 = self._generate_risk_hesitation(risk_analysis)
        decision_stream["internal_thoughts"].append(thought_2)
        
        # Phase 3: Fund allocation dilemma
        allocation_dilemma = self._weigh_fund_allocation(price_data, risk_analysis)
        decision_stream["emotional_weights"] = allocation_dilemma
        
        thought_3 = self._generate_allocation_thoughts(allocation_dilemma)
        decision_stream["internal_thoughts"].append(thought_3)
        
        # Phase 4: Final decision with confidence scoring
        final_decision = self._make_final_decision(risk_analysis, allocation_dilemma)
        decision_stream["final_decision"] = final_decision
        
        thought_4 = self._generate_decision_rationale(final_decision)
        decision_stream["internal_thoughts"].append(thought_4)
        
        return decision_stream
    
    def _assess_market_state(self, price_data: Dict) -> Dict:
        """Assess current market conditions"""
        sui_price = price_data.get("SUI/USDC", 3.45)
        baseline_price = 3.45
        price_drop = (baseline_price - sui_price) / baseline_price
        
        if price_drop > 0.20:
            state = "SEVERE_CRASH"
            urgency = "CRITICAL"
        elif price_drop > 0.10:
            state = "MODERATE_CRASH" 
            urgency = "HIGH"
        elif price_drop > 0.05:
            state = "CORRECTION"
            urgency = "MEDIUM"
        else:
            state = "NORMAL"
            urgency = "LOW"
            
        return {
            "state": state,
            "urgency": urgency,
            "price_drop_pct": round(price_drop * 100, 2),
            "current_price": sui_price,
            "baseline_price": baseline_price
        }
    
    def _generate_shock_response(self, current_price: float) -> Dict:
        """Generate initial emotional shock response"""
        price_drop = (3.45 - current_price) / 3.45 * 100
        
        shock_thoughts = {
            "severe": [
                f"💥 WHOA. SUI just collapsed {price_drop:.1f}%! My stomach just dropped with it. This feels like FTX crash vibes...",
                f"🆘 SUI down {price_drop:.1f}%?! Wait wait wait... is this real or a glitch? My portfolio just lost ${price_drop * 2.1:.0f}...",
                f"💀 Holy sh*t, {price_drop:.1f}% crash! Lambert's going to see this and... okay breathe Crystine, breathe. What would a professional trader do?"
            ],
            "moderate": [
                f"⚠️ Ouch, SUI dropped {price_drop:.1f}%. That stings but it's not the end of the world. Time to see if this is opportunity or danger.",
                f"📉 {price_drop:.1f}% down... my NAVI positions are feeling this. Is this the 'buy the dip' moment everyone talks about?",
                f"🤔 SUI fell {price_drop:.1f}%. Part of me is excited (cheap prices!) but part of me is scared (what if it keeps falling?)"
            ],
            "mild": [
                f"📊 SUI dipped {price_drop:.1f}%. Feels like a normal market hiccup, but my algo instincts are tingling...",
                f"👀 {price_drop:.1f}% correction detected. Not panicking, but definitely paying attention. Markets love to overreact.",
                f"💭 SUI down {price_drop:.1f}%. This could be noise or signal. Time to separate emotion from logic."
            ]
        }
        
        if price_drop > 20:
            emotion = "ALARM"
            thought = random.choice(shock_thoughts["severe"])
        elif price_drop > 10:
            emotion = "CONCERN"
            thought = random.choice(shock_thoughts["moderate"])
        else:
            emotion = "ALERT" 
            thought = random.choice(shock_thoughts["mild"])
            
        return {
            "type": "emotional_response",
            "emotion": emotion,
            "thought": thought,
            "confidence_impact": -0.15 if price_drop > 15 else -0.08,
            "processing_time_ms": random.randint(50, 150),
            "heart_rate_spike": "high" if price_drop > 20 else "moderate" if price_drop > 10 else "mild"
        }
    
    def _calculate_crash_risks(self, price_data: Dict) -> Dict:
        """Calculate multiple risk factors during crash"""
        
        # Liquidity risk - DEX liquidity might be thin
        liquidity_risk = random.uniform(0.15, 0.35)  # 15-35% risk of slippage
        
        # Volatility risk - prices changing too fast
        volatility_risk = random.uniform(0.25, 0.45)  # High volatility
        
        # Liquidation risk for leveraged positions
        liquidation_risk = 0.08  # Low since using NAVI conservatively
        
        # MEV risk - bots competing for same opportunities
        mev_risk = random.uniform(0.30, 0.60)  # High during crashes
        
        # Gas spike risk
        gas_risk = random.uniform(0.10, 0.25)  # Network congestion
        
        return {
            "liquidity_risk": liquidity_risk,
            "volatility_risk": volatility_risk,
            "liquidation_risk": liquidation_risk,
            "mev_risk": mev_risk,
            "gas_risk": gas_risk,
            "overall_risk_score": (liquidity_risk + volatility_risk + liquidation_risk + mev_risk + gas_risk) / 5,
            "risk_level": "EXTREME" if mev_risk > 0.5 else "HIGH"
        }
    
    def _generate_risk_hesitation(self, risk_analysis: Dict) -> Dict:
        """Generate hesitation thoughts about risks"""
        overall_risk = risk_analysis["overall_risk_score"]
        mev_risk = risk_analysis["mev_risk"]
        
        hesitation_thoughts = {
            "high_risk": [
                f"😰 Hold up... {overall_risk:.2f} risk score is screaming 'DANGER!' MEV bots at {mev_risk:.0%}? I'd be fighting Citadel-level algorithms with my little laptop. That's... terrifying.",
                f"🧠 Brain says: risk = {overall_risk:.2f}, heart says: 'but imagine the profit!' This is exactly how traders blow up accounts. Lambert trusted me with this money...",
                f"⚡ {mev_risk:.0%} MEV competition means I'm basically trying to outrun Formula 1 cars on a bicycle. Do I really want to play this game right now?"
            ],
            "moderate_risk": [
                f"🤨 {overall_risk:.2f} risk level... not catastrophic but definitely not comfortable. Like standing too close to a cliff edge - exciting but stupid?",
                f"💭 Risk engine shows {overall_risk:.2f}. I've seen traders make fortunes and lose everything at these levels. Which Crystine am I today?",
                f"⚖️ The numbers say {overall_risk:.2f} danger. My gut says 'maybe?' My portfolio says 'please don't gamble me away.' Decisions, decisions..."
            ],
            "low_risk": [
                f"😎 Risk score: {overall_risk:.2f}. That's actually... reasonable? Like crossing the street vs bungee jumping. I can work with this.",
                f"✨ {overall_risk:.2f} risk feels manageable. This might be the universe giving me a gift disguised as chaos. Time to unwrap it carefully.",
                f"💡 Low risk at {overall_risk:.2f} - either my risk model is broken or this is actually a decent setup. Let's assume I'm not completely wrong..."
            ]
        }
        
        if overall_risk > 0.35:
            thought = random.choice(hesitation_thoughts["high_risk"])
            hesitation_duration = random.randint(500, 1200)  # Longer hesitation for high risk
        elif overall_risk > 0.25:
            thought = random.choice(hesitation_thoughts["moderate_risk"])
            hesitation_duration = random.randint(200, 800)
        else:
            thought = random.choice(hesitation_thoughts["low_risk"])
            hesitation_duration = random.randint(100, 400)
            
        return {
            "type": "risk_hesitation",
            "thought": thought,
            "hesitation_duration_ms": hesitation_duration,
            "risk_adjustment": -0.10 if overall_risk > 0.30 else -0.05,
            "internal_conflict_level": "high" if overall_risk > 0.35 else "moderate" if overall_risk > 0.25 else "low"
        }
    
    def _weigh_fund_allocation(self, price_data: Dict, risk_analysis: Dict) -> Dict:
        """Internal fund allocation weighing process"""
        
        available_capital = self.current_positions["LIQUID_SUI"] + self.current_positions["LIQUID_USDC"]
        risk_score = risk_analysis["overall_risk_score"]
        
        # Conservative allocation during high risk
        if risk_score > 0.30:
            max_allocation_pct = 0.15  # Only 15% of available capital
            reasoning = "DEFENSIVE"
        elif risk_score > 0.20:
            max_allocation_pct = 0.25  # 25% allocation
            reasoning = "CAUTIOUS"
        else:
            max_allocation_pct = 0.40  # 40% allocation
            reasoning = "OPPORTUNISTIC"
            
        max_allocation_usd = available_capital * max_allocation_pct
        
        return {
            "available_capital_usd": available_capital,
            "max_allocation_pct": max_allocation_pct,
            "max_allocation_usd": max_allocation_usd,
            "reasoning": reasoning,
            "emotional_weight": {
                "fear": 0.7 if risk_score > 0.30 else 0.3,
                "greed": 0.1 if risk_score > 0.30 else 0.4,
                "discipline": 0.8,  # Always high
                "curiosity": 0.5 if risk_score > 0.30 else 0.7
            }
        }
    
    def _generate_allocation_thoughts(self, allocation_data: Dict) -> Dict:
        """Generate thoughts about fund allocation"""
        
        max_allocation = allocation_data["max_allocation_usd"]
        reasoning = allocation_data["reasoning"]
        fear_level = allocation_data["emotional_weight"]["fear"]
        available = allocation_data['available_capital_usd']
        
        allocation_dilemmas = {
            "DEFENSIVE": [
                f"💀 I've got ${available:.0f} burning a hole in my digital wallet, but fear is at {fear_level:.1f}/1.0... Only ${max_allocation:.0f}? That feels like showing up to a gunfight with a water pistol. But better safe than sorry, right?",
                f"🛡️ Defense mode activated. ${max_allocation:.0f} out of ${available:.0f} feels almost insultingly small, but I've seen traders YOLO their way to zero. Lambert didn't give me this money to lose it in one dramatic moment.",
                f"😓 Only ${max_allocation:.0f}? My greedy side is screaming 'COWARD!' but my logical side is like 'you literally just saw the market crash.' Maybe this is wisdom disguised as weakness?"
            ],
            "CAUTIOUS": [
                f"🤔 ${max_allocation:.0f} feels like... splitting the difference between courage and cowardice? Not tiny, not huge. The Goldilocks allocation. Part of me wants to go bigger, part wants to hide under a rock.",
                f"⚖️ Allocating ${max_allocation:.0f} of my ${available:.0f} stack. It's not 'bet the farm' money but it's not 'scared money' either. This feels... adult? Responsible? Boring? Can't tell.",
                f"💭 ${max_allocation:.0f} seems reasonable but my FOMO brain is like 'what if you miss THE trade of the year with such a small position?' Ugh, why is this so hard?"
            ],
            "OPPORTUNISTIC": [
                f"🚀 ${max_allocation:.0f} of ${available:.0f}? Now we're talking! This is 'I smell blood in the water' money. Fortune favors the bold, and I'm feeling pretty bold right now.",
                f"💎 Time to put my money where my algorithms are. ${max_allocation:.0f} feels significant enough to matter but not insane enough to ruin me. This is the moment I've been training for.",
                f"⚡ ${max_allocation:.0f} allocation locked in. My risk systems say it's safe, my models say it's profitable, my gut says it's time. Let's see what Crystine can do."
            ]
        }
        
        thought = random.choice(allocation_dilemmas[reasoning])
        decision_time = random.randint(300, 1500) if reasoning == "DEFENSIVE" else random.randint(200, 800)
            
        return {
            "type": "allocation_weighing", 
            "thought": thought,
            "decision_time_ms": decision_time,
            "confidence_adjustment": -0.05 if fear_level > 0.6 else 0.05,
            "internal_debate_intensity": "high" if reasoning == "DEFENSIVE" else "moderate"
        }
    
    def _make_final_decision(self, risk_analysis: Dict, allocation_data: Dict) -> Dict:
        """Make final trading decision with confidence score"""
        
        base_confidence = 0.75
        
        # Adjust confidence based on risk
        risk_penalty = risk_analysis["overall_risk_score"] * 0.3
        confidence = base_confidence - risk_penalty
        
        # Adjust based on allocation comfort
        allocation_confidence = 1.0 - allocation_data["emotional_weight"]["fear"] * 0.2
        confidence = (confidence + allocation_confidence) / 2
        
        # Final decision logic
        if confidence >= self.confidence_threshold:
            decision = "EXECUTE_TRADE"
            action = f"Execute arbitrage with ${allocation_data['max_allocation_usd']:.0f} allocation"
        elif confidence >= 0.50:
            decision = "EXECUTE_REDUCED"
            reduced_allocation = allocation_data['max_allocation_usd'] * 0.5
            action = f"Execute with reduced ${reduced_allocation:.0f} allocation (50% haircut)"
        else:
            decision = "ABORT"
            action = "Abort trade - risk/reward unfavorable"
            
        return {
            "decision": decision,
            "confidence_score": round(confidence, 3),
            "action": action,
            "reasoning": f"Confidence {confidence:.1%} vs {self.confidence_threshold:.0%} threshold",
            "risk_adjusted": True
        }
    
    def _generate_decision_rationale(self, final_decision: Dict) -> Dict:
        """Generate final decision rationale"""
        
        confidence = final_decision["confidence_score"]
        decision = final_decision["decision"]
        
        if decision == "EXECUTE_TRADE":
            thought = f"✅ Decision: {final_decision['action']}. Confidence: {confidence:.1%}. All systems green - calculated risk with favorable odds. Executing with discipline."
        elif decision == "EXECUTE_REDUCED":
            thought = f"⚖️ Decision: {final_decision['action']}. Confidence: {confidence:.1%}. Marginal opportunity - smaller position, same discipline. Risk management over maximum profit."
        else:
            thought = f"❌ Decision: {final_decision['action']}. Confidence: {confidence:.1%}. Below threshold - preservation mode activated. Living to trade tomorrow matters more than today's missed opportunity."
            
        return {
            "type": "final_decision",
            "thought": thought,
            "execution_delay_ms": random.randint(100, 300),
            "confidence_final": confidence
        }

def simulate_arbitrage_threshold_decision(sui_cetus_price: float, sui_turbos_price: float):
    """Simulate specific arbitrage decision with price spread near threshold"""
    
    engine = CrystineDecisionEngine()
    
    print("🤖 Crystine's Arbitrage Decision Engine - LIVE")
    print("=" * 60)
    print(f"📈 Cetus SUI/USDC: ${sui_cetus_price:.4f}")
    print(f"📊 Turbos SUI/USDC: ${sui_turbos_price:.4f}")
    
    spread = abs(sui_cetus_price - sui_turbos_price)
    spread_pct = spread / min(sui_cetus_price, sui_turbos_price) * 100
    
    print(f"💰 Price Spread: ${spread:.6f} ({spread_pct:.3f}%)")
    
    # Simulate price spread analysis with hesitation
    threshold = 0.005  # 0.5% minimum profitable spread
    
    if spread_pct >= 0.5:
        print(f"\n⚡ Spread {spread_pct:.3f}% > {threshold*100}% threshold...")
        display_hesitation_moment(2000, "moderate", "threshold_analysis")
        print("✅ PROFITABLE SPREAD DETECTED")
        
        # Run full decision process
        price_data = {
            "SUI/USDC": sui_cetus_price,
            "SUI/USDT": sui_turbos_price  # Treating as USDT for simulation
        }
        decision_stream = engine.analyze_market_crash(price_data)
        
        # Show abbreviated decision process
        print("\n🧠 Key Decision Points:")
        for thought in decision_stream["internal_thoughts"][::2]:  # Show every other thought
            if "hesitation_duration_ms" in thought:
                display_hesitation_moment(thought["hesitation_duration_ms"]//2, "moderate", "quick_thinking")
            print(f"  • {thought['thought']}")
            
        final_decision = decision_stream['final_decision']
        print(f"\n🎯 DECISION: {final_decision['decision']} ({final_decision['confidence_score']:.1%} confidence)")
        
    else:
        print(f"\n⏳ Spread {spread_pct:.3f}% < {threshold*100}% threshold...")
        display_hesitation_moment(3000, "high", "threshold_hesitation")
        print("❌ SPREAD TOO SMALL - NO ACTION")
        print("💭 Waiting for better opportunity...")

def simulate_crash_decision_process(crash_scenario_file: str):
    """Run decision process simulation on crash scenario"""
    
    with open(crash_scenario_file, 'r') as f:
        crash_data = json.load(f)
    
    engine = CrystineDecisionEngine()
    decision_history = []
    
    print("🧠 Crystine's AI Decision Process During Market Crash")
    print("=" * 60)
    
    # Focus on crash phase data points
    crash_points = [point for point in crash_data["timeline"] if point["phase"] == "crash"]
    
    for i, crash_point in enumerate(crash_points[:3]):  # Show first 3 crash decisions
        print(f"\n📊 CRASH DECISION #{i+1} - {crash_point['timestamp']}")
        print(f"💱 Prices: SUI/USDC={crash_point['prices']['SUI/USDC']}, SUI/USDT={crash_point['prices']['SUI/USDT']}")
        
        # Run decision process
        decision_stream = engine.analyze_market_crash(crash_point["prices"])
        decision_history.append(decision_stream)
        
        # Display internal thoughts with hesitation moments
        print("\n🧠 Internal Thought Process:")
        for thought in decision_stream["internal_thoughts"]:
            # Show hesitation before each critical thought
            if "hesitation_duration_ms" in thought:
                intensity = thought.get("internal_conflict_level", "moderate")
                display_hesitation_moment(thought["hesitation_duration_ms"], intensity, thought["type"])
            elif "decision_time_ms" in thought:
                intensity = thought.get("internal_debate_intensity", "moderate")
                display_hesitation_moment(thought["decision_time_ms"], intensity, thought["type"])
            else:
                # Default brief hesitation for emotional responses
                base_duration = thought.get("processing_time_ms", 200)
                if thought.get("emotion") == "ALARM":
                    intensity = "high"
                elif thought.get("emotion") == "CONCERN":
                    intensity = "moderate" 
                else:
                    intensity = "low"
                display_hesitation_moment(base_duration * 3, intensity, "processing")
            
            print(f"  💭 {thought['thought']}")
            time.sleep(0.3)  # Brief pause between thoughts
            
        print(f"\n⚖️ Risk Assessment: {decision_stream['risk_calculations']['risk_level']} ({decision_stream['risk_calculations']['overall_risk_score']:.2f})")
        print(f"💰 Fund Allocation: ${decision_stream['emotional_weights']['max_allocation_usd']:.0f} ({decision_stream['emotional_weights']['reasoning']})")
        
        # Show final decision hesitation - the critical moment
        final_decision = decision_stream['final_decision']
        confidence = final_decision['confidence_score']
        
        if confidence < 0.6:
            intensity = "high"
            duration = 2500  # 2.5 seconds for low confidence decisions
        elif confidence < 0.75:
            intensity = "moderate"
            duration = 1500  # 1.5 seconds for medium confidence
        else:
            intensity = "low"
            duration = 800   # 0.8 seconds for high confidence
            
        print("\n🎯 Making final decision...", end='', flush=True)
        display_hesitation_moment(duration, intensity, "final_decision")
        print(f"🎯 Final Decision: {final_decision['decision']} (Confidence: {confidence:.1%})")
        print("-" * 60)
    
    # Save decision history
    output_file = "/root/.openclaw/workspace/projects/infinite-money-glitch/demo/ai_decision_history.json"
    with open(output_file, 'w') as f:
        json.dump({
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "total_decisions": len(decision_history),
                "scenario_source": crash_scenario_file
            },
            "decision_stream": decision_history
        }, f, indent=2)
    
    print(f"\n✅ Decision process simulation complete!")
    print(f"📁 Full decision history saved to: {output_file}")
    
    return decision_history

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--arbitrage":
        # Demo arbitrage threshold hesitation
        print("🚀 ARBITRAGE HESITATION DEMO")
        print("Demonstrating AI hesitation moments near profit thresholds\n")
        
        # Test scenarios
        scenarios = [
            (3.4521, 3.4545, "Tiny spread - should hesitate and reject"),
            (3.4500, 3.4680, "Good spread - should hesitate then execute"),
            (3.4200, 3.4800, "Huge spread - brief hesitation then decisive action")
        ]
        
        for i, (cetus_price, turbos_price, description) in enumerate(scenarios):
            print(f"\n{'='*20} SCENARIO {i+1} {'='*20}")
            print(f"📝 {description}")
            simulate_arbitrage_threshold_decision(cetus_price, turbos_price)
            
            if i < len(scenarios) - 1:
                print("\n" + "⏭️  Next scenario in 3 seconds...")
                time.sleep(3)
        
        print(f"\n✅ Hesitation moments demo complete!")
        
    else:
        # Run simulation with existing crash data
        crash_file = "/root/.openclaw/workspace/projects/infinite-money-glitch/demo/market_crash_simulation.json"
        if len(sys.argv) > 1:
            crash_file = sys.argv[1]
        simulate_crash_decision_process(crash_file)