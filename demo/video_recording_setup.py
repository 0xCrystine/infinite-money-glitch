#!/usr/bin/env python3
"""
Video Recording Setup for Hackathon Demo
Prepares environment and scripts for clean arbitrage demo capture
"""

import os
import sys
import json
import time
from datetime import datetime

def print_step(step_num, title, emoji="🎬"):
    print(f"\n{emoji} Step {step_num}: {title}")
    print("─" * 50)

def check_dependencies():
    """Check if all required tools and scripts are available"""
    print_step(1, "Checking Demo Dependencies", "🔍")
    
    required_files = [
        "/root/.openclaw/workspace/projects/infinite-money-glitch/demo/hackathon_video_final.py",
        "/root/.openclaw/workspace/projects/infinite-money-glitch/demo/auto_demo_for_recording.py",
        "/root/.openclaw/workspace/projects/infinite-money-glitch/demo/ai_transparency_dashboard.py"
    ]
    
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ Found: {os.path.basename(file_path)}")
        else:
            print(f"❌ Missing: {os.path.basename(file_path)}")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n⚠️ Missing {len(missing_files)} required files!")
        return False
    
    print("\n✅ All demo files present!")
    return True

def prepare_recording_environment():
    """Set up clean terminal environment for recording"""
    print_step(2, "Preparing Recording Environment", "📹")
    
    # Clear terminal
    os.system('clear')
    
    # Set up optimal terminal size for recording
    print("Setting optimal terminal size...")
    os.system('printf "\\e[8;35;120t"')  # 35 rows, 120 columns
    
    # Create recording metadata
    metadata = {
        "recording_session": datetime.now().isoformat(),
        "demo_version": "hackathon_final",
        "terminal_size": "120x35",
        "recording_fps": 30,
        "demo_duration_estimate": "3-5 minutes",
        "sections": [
            "AI Consciousness Display",
            "Live Arbitrage Detection", 
            "Strategy Execution",
            "Profit Calculation",
            "System Learning"
        ]
    }
    
    with open('/root/.openclaw/workspace/projects/infinite-money-glitch/demo/recording_metadata.json', 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print("✅ Terminal configured for optimal recording")
    print("✅ Recording metadata saved")

def create_demo_script_menu():
    """Create an interactive menu for selecting demo content"""
    print_step(3, "Demo Script Options", "🎭")
    
    demo_options = {
        "1": {
            "name": "Full Cinematic Demo",
            "script": "hackathon_video_final.py",
            "duration": "4-5 minutes",
            "description": "Complete story with AI consciousness, arbitrage execution, and learning"
        },
        "2": {
            "name": "Automated Quick Demo", 
            "script": "auto_demo_for_recording.py",
            "duration": "2-3 minutes",
            "description": "Fast-paced automated execution perfect for attention-grabbing intro"
        },
        "3": {
            "name": "AI Transparency Dashboard",
            "script": "ai_transparency_dashboard.py", 
            "duration": "1-2 minutes",
            "description": "Focus on AI decision-making transparency and explainability"
        }
    }
    
    print("Available Demo Scripts:")
    for key, option in demo_options.items():
        print(f"  {key}. {option['name']} ({option['duration']})")
        print(f"     📝 {option['description']}")
        print()
    
    return demo_options

def setup_recording_commands():
    """Generate ready-to-use recording commands"""
    print_step(4, "Recording Commands Ready", "⚡")
    
    base_path = "/root/.openclaw/workspace/projects/infinite-money-glitch/demo"
    
    commands = {
        "Start Full Demo": f"cd {base_path} && python3 hackathon_video_final.py",
        "Start Quick Demo": f"cd {base_path} && python3 auto_demo_for_recording.py", 
        "Start AI Dashboard": f"cd {base_path} && python3 ai_transparency_dashboard.py",
        "Reset Terminal": "clear && printf '\\e[8;35;120t'"
    }
    
    print("📋 Copy-paste commands for recording:")
    print()
    for name, cmd in commands.items():
        print(f"🔸 {name}:")
        print(f"   {cmd}")
        print()
    
    return commands

def create_recording_checklist():
    """Generate pre-recording checklist"""
    print_step(5, "Pre-Recording Checklist", "📋")
    
    checklist = [
        "🎬 Screen recording software ready (OBS, QuickTime, etc.)",
        "🖥️ Terminal size set to 120x35 for optimal readability", 
        "🔇 Notifications disabled to avoid interruptions",
        "🎨 Terminal theme set to high-contrast for better video quality",
        "💾 Sufficient disk space for video recording",
        "⚡ Demo scripts tested and working",
        "📝 Talking points or script ready if doing voice-over",
        "🎯 Recording length target: 3-5 minutes max for engagement"
    ]
    
    print("Pre-Recording Checklist:")
    for item in checklist:
        print(f"  □ {item}")
    
    print("\n💡 Pro Tips for Better Recording:")
    print("  • Record in 1080p or higher for crisp text")
    print("  • Use consistent timing - not too fast, not too slow")
    print("  • If something goes wrong, don't panic - just restart")
    print("  • Consider recording multiple takes and editing later")

def main():
    print("🎬 Hackathon Demo Video Recording Setup")
    print("=====================================")
    
    # Check environment
    if not check_dependencies():
        print("\n❌ Setup incomplete - missing required files")
        sys.exit(1)
    
    # Prepare recording environment  
    prepare_recording_environment()
    
    # Show demo options
    demo_options = create_demo_script_menu()
    
    # Generate commands
    commands = setup_recording_commands()
    
    # Show checklist
    create_recording_checklist()
    
    print("\n🎯 RECORDING SETUP COMPLETE!")
    print("=" * 50)
    print("💡 Everything is ready for demo video capture")
    print("📹 Start your screen recording and run one of the demo commands above")
    print("🏆 Good luck with the hackathon submission!")

if __name__ == "__main__":
    main()