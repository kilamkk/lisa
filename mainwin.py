#!/usr/bin/env python3
"""
Windows Agent Main Script
Orchestrates the behavior-driven Windows automation system
"""

import sys
import os
import json
from behaviourwin import BehaviourWin
from handlerswin import cleanup_onedrive_documents

def get_data_file_path(filename):
    """Get the path to data files, handling both development and packaged environments"""
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        base_path = sys._MEIPASS
    else:
        # Running as Python script
        base_path = os.path.dirname(os.path.abspath(__file__))
    
    return os.path.join(base_path, filename)

def load_config():
    """Load the Windows agent configuration"""
    config_path = get_data_file_path('agent_config.json')
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        print(f"✅ Configuration loaded from: {config_path}")
        return config
    except FileNotFoundError:
        print(f"❌ Configuration file not found: {config_path}")
        print("💡 Please ensure agent_config.json exists in the same directory as this script")
        return None
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in configuration file: {e}")
        return None

def validate_config(config):
    """Validate the configuration structure"""
    required_fields = ["role", "work_start_time", "work_end_time", "activity_rate"]
    missing_fields = [field for field in required_fields if field not in config]
    
    if missing_fields:
        print(f"❌ Missing required configuration fields: {missing_fields}")
        return False
    
    # Validate role
    valid_roles = ["user", "admin", "dev"]
    if config["role"] not in valid_roles:
        print(f"❌ Invalid role '{config['role']}'. Must be one of: {valid_roles}")
        return False
    
    # Validate activity rate
    activity_rate = config.get("activity_rate", 1.0)
    if not isinstance(activity_rate, (int, float)) or activity_rate <= 0:
        print(f"❌ Invalid activity_rate '{activity_rate}'. Must be a positive number")
        return False
    
    print("✅ Configuration validation passed")
    return True

def agent_worker(config):
    """Start the Windows agent behavior loop"""
    print("🚀 Starting Windows Agent Worker...")
    print(f"   Role: {config['role']}")
    print(f"   Work Hours: {config['work_start_time']} - {config['work_end_time']}")
    print(f"   Activity Rate: {config['activity_rate']}")
    print(f"   Actions Available: {len(config.get('actions', []))}")
    
    try:
        agent = BehaviourWin(config)
        
        def action_func(action):
            """Callback function to log actions"""
            print(f"🎯 Windows Agent executing: {action.get('name', 'unknown')}")
        
        print("\n🔄 Starting behavior loop... (Press Ctrl+C to stop)")
        agent.run_loop(action_func)
        
    except KeyboardInterrupt:
        print("\n⏹️  Agent stopped by user")
        print("🧹 Performing cleanup...")
        cleanup_onedrive_documents()
    except Exception as e:
        print(f"\n❌ Agent error: {e}")
        print("💡 Check the configuration and try again")
        print("🧹 Performing cleanup...")
        cleanup_onedrive_documents()

def test_mode():
    """Run a quick test of the system without the full loop"""
    print("🧪 Running Windows Agent in Test Mode...")
    
    config = load_config()
    if not config:
        return False
    
    if not validate_config(config):
        return False
    
    try:
        # Test behavior creation
        agent = BehaviourWin(config)
        print("✅ BehaviourWin created successfully")
        
        # Test action generation
        action = agent.get_next_action()
        print(f"✅ Generated test action: {action.get('name', 'unknown')}")
        
        # Test status
        status = agent.get_status()
        print(f"✅ Agent status: {status}")
        
        print("\n🎉 Test mode completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Test mode failed: {e}")
        return False

def print_usage():
    """Print usage information"""
    print("""
🪟 Windows LISA Agent
Usage: python mainwin.py [OPTIONS]

OPTIONS:
  --test    Run in test mode (quick validation without full loop)
  --help    Show this help message

EXAMPLES:
  python mainwin.py          # Start the agent normally
  python mainwin.py --test   # Run test mode
  
CONFIGURATION:
  Edit agent_config.json to customize:
  - role: "user", "admin", or "dev"
  - work_start_time: "09:00:00" 
  - work_end_time: "18:00:00"
  - activity_rate: 0.8 (0.1 to 1.0)
  - actions: List of custom actions
""")

def main():
    """Main entry point"""
    print("🪟 Windows LISA Agent - Behavior-Driven Automation")
    print("=" * 60)
    
    # Handle command line arguments
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ["--help", "-h"]:
            print_usage()
            return
        elif arg in ["--test", "-t"]:
            if test_mode():
                sys.exit(0)
            else:
                sys.exit(1)
        else:
            print(f"❌ Unknown argument: {arg}")
            print_usage()
            sys.exit(1)
    
    # Normal operation
    config = load_config()
    if not config:
        print("\n💡 Create an agent_config.json file with your settings to continue")
        sys.exit(1)
    
    if not validate_config(config):
        print("\n💡 Fix the configuration errors and try again")
        sys.exit(1)
    
    # Start the agent
    agent_worker(config)

if __name__ == "__main__":
    main() 