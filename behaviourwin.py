import time
import datetime
import random
from handlerswin import cleanup_onedrive_documents

class BehaviourWin:
    def __init__(self, config):
        self.config = config
        self.activity_rate = self.config.get("activity_rate", 1.0)
        self.handler = self.get_handler()
    
    def isActive(self):
        """Check if current time is within configured work hours"""
        now = datetime.datetime.now().time()
        start = datetime.time.fromisoformat(self.config["work_start_time"])
        end = datetime.time.fromisoformat(self.config["work_end_time"])
        return start <= now < end
    
    def get_next_action(self):
        """Get the next action from the role-specific handler"""
        return self.handler.work(self.config)
    
    def get_handler(self):
        """Initialize the appropriate handler based on role configuration"""
        # Import here to avoid circular imports and allow for future handler refactoring
        try:
            from handlerswin import DevHandlerWin, AdminHandlerWin, UserHandlerWin
        except ImportError:
            # Fallback for current handler structure during migration
            from handlerswin import AdminHandler as AdminHandlerWin, UserHandler as UserHandlerWin
            # DevHandlerWin doesn't exist yet, will create in Phase 2
            DevHandlerWin = UserHandlerWin
        
        role = self.config.get("role", "user").lower()
        
        if role == "dev":
            return DevHandlerWin()
        elif role == "admin":
            return AdminHandlerWin()
        elif role == "user":
            return UserHandlerWin()
        else:
            raise ValueError(f"Unknown role: {role}")

    def run_loop(self, action_func=None):
        """
        Main behavior simulation loop.
        
        Args:
            action_func: Optional callback function to log/process actions
        """
        print(f"[BEHAVIOUR] Starting Windows agent behavior loop for role: {self.config.get('role', 'unknown')}")
        print(f"[BEHAVIOUR] Work hours: {self.config.get('work_start_time')} - {self.config.get('work_end_time')}")
        print(f"[BEHAVIOUR] Activity rate: {self.activity_rate}")
        
        while True:
            try:
                if self.isActive():
                    # Only perform actions during work hours
                    if random.random() < min(self.activity_rate, 1.0):
                        action = self.get_next_action()
                        
                        if action_func:
                            action_func(action)
                        
                        # Execute the action
                        if action and "run" in action:
                            print(f"[BEHAVIOUR] Executing action: {action.get('name', 'unknown')}")
                            action["run"]()
                        else:
                            print(f"[BEHAVIOUR] Invalid action received: {action}")
                        
                        # Variable action duration based on activity rate
                        action_duration = random.uniform(1, 3) / max(self.activity_rate, 0.1)
                        time.sleep(action_duration)
                    
                    # Pause between action attempts
                    pause = random.uniform(1, 5) / max(self.activity_rate, 0.1)
                    time.sleep(pause)
                else:
                    # Outside work hours - longer sleep
                    print(f"[BEHAVIOUR] Outside work hours, sleeping...")
                    time.sleep(60)
                    
            except KeyboardInterrupt:
                print(f"[BEHAVIOUR] Stopping behavior loop...")
                print("[BEHAVIOUR] Performing cleanup...")
                cleanup_onedrive_documents()
                break
            except Exception as e:
                print(f"[BEHAVIOUR] Error in behavior loop: {e}")
                print("[BEHAVIOUR] Performing cleanup...")
                cleanup_onedrive_documents()
                time.sleep(5)  # Brief pause before continuing
    
    def get_status(self):
        """Get current status information"""
        return {
            "role": self.config.get("role"),
            "is_active": self.isActive(),
            "activity_rate": self.activity_rate,
            "work_hours": f"{self.config.get('work_start_time')} - {self.config.get('work_end_time')}"
        } 