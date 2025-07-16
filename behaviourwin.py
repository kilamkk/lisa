import time
import datetime
import random
import requests
from handlerswin import cleanup_onedrive_documents


def send_heartbeat(employee_id, backend_url="http://localhost:8000"):
    """Send heartbeat to backend server to indicate agent is active"""
    url = f"{backend_url}/agents/{employee_id}/heartbeat"
    try:
        response = requests.post(url, json={"status": "ok"}, timeout=10)
        print(f"[HEARTBEAT] Sent heartbeat, status: {response.status_code}")
        return response.status_code == 200
    except Exception as e:
        print(f"[HEARTBEAT] Failed to send heartbeat: {e}")
        return False

class BehaviourWin:
    def __init__(self, config):
        self.config = config
        self.activity_rate = self.config.get("activity_rate", 1.0)
        self.handler = self.get_handler()
        self.heartbeat_interval = 2 * 60 * 60  # 2 hours in seconds
        self.backend_url = "http://localhost:8000"
    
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
        
        last_heartbeat = 0
        
        while True:
            try:
                current_time = time.time()
                
                # Send heartbeat every 2 hours
                if current_time - last_heartbeat > self.heartbeat_interval:
                    send_heartbeat(self.config.get("employee_id", 0), backend_url=self.backend_url)
                    last_heartbeat = current_time
                
                if self.isActive():
                    # Only perform actions during work hours
                    if random.random() < min(self.activity_rate, 1.0):
                        action = self.get_next_action()
                        
                        if action_func:
                            action_func(action)
                        
                        # Execute the action using centralized dispatcher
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
                self.end_of_day_cleanup()
                break
            except Exception as e:
                print(f"[BEHAVIOUR] Error in behavior loop: {e}")
                print("[BEHAVIOUR] Performing cleanup...")
                self.end_of_day_cleanup()
                time.sleep(5)  # Brief pause before continuing
    
    def end_of_day_cleanup(self):
        """Perform end-of-day cleanup tasks"""
        try:
            # Call existing OneDrive cleanup
            cleanup_onedrive_documents()
            
            print("[CLEANUP] End-of-day cleanup completed successfully")
            
        except Exception as e:
            print(f"[CLEANUP] Error during end-of-day cleanup: {e}")
    
    def get_status(self):
        """Get current status information"""
        return {
            "role": self.config.get("role"),
            "is_active": self.isActive(),
            "activity_rate": self.activity_rate,
            "work_hours": f"{self.config.get('work_start_time')} - {self.config.get('work_end_time')}"
        } 