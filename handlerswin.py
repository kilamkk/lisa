import subprocess
import random
import aiohttp
import asyncio
import os
import time
from wordwin.wordwin import Wordwin
from excelwin.excelwin import Excelwin
from adminwin.adminwin import AdminWin

# Process management imports
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    psutil = None
    PSUTIL_AVAILABLE = False

# Keyboard automation imports
try:
    import pyautogui
    PYAUTOGUI_AVAILABLE = True
    pyautogui.FAILSAFE = True  # Enable failsafe (move mouse to top-left corner to stop)
except ImportError:
    pyautogui = None
    PYAUTOGUI_AVAILABLE = False

# Browser automation imports
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
    from selenium.webdriver.chrome.service import Service as ChromeService
    from selenium.webdriver.firefox.service import Service as FirefoxService
    from selenium.webdriver.edge.service import Service as EdgeService
    from selenium.webdriver.chrome.options import Options as ChromeOptions
    from selenium.webdriver.firefox.options import Options as FirefoxOptions
    from selenium.webdriver.edge.options import Options as EdgeOptions
    SELENIUM_AVAILABLE = True
except ImportError:
    webdriver = None
    By = None
    Keys = None
    SELENIUM_AVAILABLE = False

def safe_run_win(cmd, shell=True, visible_window=True):
    """Windows-equivalent of Linux safe_run function with visible terminal option"""
    try:
        print(f"[LOG] Running Windows command: {cmd}")
        
        if visible_window:
            # Open command in a new visible command prompt window
            if isinstance(cmd, str):
                # For string commands, open in new CMD window that auto-closes after 15 seconds
                full_cmd = f'start cmd /k "{cmd} & echo. & echo Command completed. Window will close in 15 seconds... & timeout /t 15 /nobreak >nul & exit"'
                subprocess.run(full_cmd, shell=True)
                print(f"[LOG] Command '{cmd}' opened in new terminal window (auto-closes in 15 seconds)")
            else:
                # For list commands, join them and open in new CMD window that auto-closes after 15 seconds
                cmd_str = " ".join(cmd)
                full_cmd = f'start cmd /k "{cmd_str} & echo. & echo Command completed. Window will close in 15 seconds... & timeout /t 15 /nobreak >nul & exit"'
                subprocess.run(full_cmd, shell=True)
                print(f"[LOG] Command '{cmd_str}' opened in new terminal window (auto-closes in 15 seconds)")
        else:
            # Original hidden execution for non-dev commands
            if isinstance(cmd, str):
                result = subprocess.run(cmd, shell=shell, check=True, capture_output=True, text=True)
            else:
                result = subprocess.run(cmd, shell=shell, check=True, capture_output=True, text=True)
            print(f"[LOG] Command completed with code: {result.returncode}")
            if result.stdout:
                print(f"[OUTPUT] {result.stdout.strip()}")
                
    except Exception as e:
        print(f"[ERROR] Error executing {cmd}: {e}")

def safe_run_win_hidden(cmd, shell=True):
    """Run Windows command hidden (for system commands that don't need visibility)"""
    return safe_run_win(cmd, shell=shell, visible_window=False)

def human_like_command_execution(cmd):
    """
    Execute command following human-like pattern:
    1. Press start
    2. Type cmd
    3. Press enter
    4. Wait a second
    5. Type the command
    6. Wait 5 seconds
    7. Type exit()
    """
    if not PYAUTOGUI_AVAILABLE:
        print("[ERROR] pyautogui not available! Falling back to safe_run_win...")
        safe_run_win(cmd, visible_window=True)
        return
    
    try:
        print(f"[HUMAN-CMD] Starting human-like command execution: {cmd}")
        
        # Step 1: Press start (Windows key)
        print("[HUMAN-CMD] Step 1: Pressing Windows key...")
        pyautogui.press('win')
        time.sleep(0.5)  # Brief pause for start menu to open
        
        # Step 2: Type cmd
        print("[HUMAN-CMD] Step 2: Typing 'cmd'...")
        pyautogui.write('cmd')
        time.sleep(0.3)  # Brief pause for typing
        
        # Step 3: Press enter
        print("[HUMAN-CMD] Step 3: Pressing Enter...")
        pyautogui.press('enter')
        
        # Step 4: Wait a second for command prompt to open
        print("[HUMAN-CMD] Step 4: Waiting 3 seconds for CMD to open...")
        time.sleep(3)
        
        # Step 5: Type the command
        print(f"[HUMAN-CMD] Step 5: Typing command '{cmd}'...")
        pyautogui.write(cmd, interval=0.1)
        pyautogui.press('enter')
        
        # Step 6: Wait 5 seconds to see the output
        print("[HUMAN-CMD] Step 6: Waiting 5 seconds to view output...")
        time.sleep(5)
        
        # Step 7: Type exit() to close command prompt
        print("[HUMAN-CMD] Step 7: Typing 'exit()' to close...")
        pyautogui.write('exit()')
        pyautogui.press('enter')
        
        print(f"[HUMAN-CMD] Human-like command execution completed: {cmd}")
        
    except Exception as e:
        print(f"[ERROR] Human-like command execution failed: {e}")
        print("[FALLBACK] Using safe_run_win instead...")
        safe_run_win(cmd, visible_window=True)

def human_like_browser_automation(url):
    """
    Execute browser automation following human-like pattern:
    1. Press start
    2. Type edge
    3. Press enter
    4. Type the website URL manually
    5. Press enter
    6. Wait 15 seconds
    7. Close edge
    """
    if not PYAUTOGUI_AVAILABLE:
        print("[ERROR] pyautogui not available! Falling back to simple browser opening...")
        simple_browser_open(url)
        return
    
    try:
        print(f"[HUMAN-BROWSER] Starting human-like browser automation for: {url}")
        
        # Step 1: Press start (Windows key)
        print("[HUMAN-BROWSER] Step 1: Pressing Windows key...")
        pyautogui.press('win')
        time.sleep(0.5)  # Brief pause for start menu to open
        
        # Step 2: Type edge
        print("[HUMAN-BROWSER] Step 2: Typing 'edge'...")
        pyautogui.write('edge', interval=0.1)
        time.sleep(0.3)  # Brief pause for typing
        
        # Step 3: Press enter
        print("[HUMAN-BROWSER] Step 3: Pressing Enter to open Edge...")
        pyautogui.press('enter')
        
        # Wait for browser to open
        print("[HUMAN-BROWSER] Waiting 3 seconds for Edge to open...")
        time.sleep(3)
        
        # Step 4: Type the website URL manually
        print(f"[HUMAN-BROWSER] Step 4: Typing URL '{url}'...")
        pyautogui.write(url, interval=0.1)
        
        # Step 5: Press enter to navigate
        print("[HUMAN-BROWSER] Step 5: Pressing Enter to navigate...")
        pyautogui.press('enter')
        
        # Step 6: Wait 15 seconds to view the page
        print("[HUMAN-BROWSER] Step 6: Waiting 15 seconds to view page...")
        time.sleep(15)
        
        # Step 7: Close Edge
        print("[HUMAN-BROWSER] Step 7: Closing Edge...")
        pyautogui.hotkey('alt', 'f4')  # Alt+F4 to close window
        
        print(f"[HUMAN-BROWSER] Human-like browser automation completed for: {url}")
        
    except Exception as e:
        print(f"[ERROR] Human-like browser automation failed: {e}")
        print("[FALLBACK] Using simple browser opening instead...")
        simple_browser_open(url)

def kill_browser_processes(browser_name):
    """Forcefully kill all browser processes after automation"""
    try:
        if PSUTIL_AVAILABLE:
            # Use psutil for more precise process killing
            process_names = {
                'chrome': ['chrome.exe', 'chromedriver.exe'],
                'firefox': ['firefox.exe', 'geckodriver.exe'], 
                'edge': ['msedge.exe', 'msedgedriver.exe']
            }
            
            processes_to_kill = process_names.get(browser_name, [])
            killed_count = 0
            
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    if proc.info['name'].lower() in [p.lower() for p in processes_to_kill]:
                        proc.kill()
                        killed_count += 1
                        print(f"[APP.KILL] Killed {proc.info['name']} (PID: {proc.info['pid']})")
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass
            
            if killed_count > 0:
                print(f"[APP.KILL] Forcefully terminated {killed_count} {browser_name} processes")
            else:
                print(f"[APP.KILL] No {browser_name} processes found to kill")
        else:
            # Fallback to Windows taskkill command
            process_names = {
                'chrome': 'chrome.exe',
                'firefox': 'firefox.exe',
                'edge': 'msedge.exe'
            }
            
            process_name = process_names.get(browser_name)
            if process_name:
                safe_run_win_hidden(f'taskkill /f /im {process_name}')
                print(f"[APP.KILL] Used taskkill to terminate {process_name}")
                
    except Exception as e:
        print(f"[APP.KILL] Error killing {browser_name} processes: {e}")
        # Final fallback - try taskkill anyway
        try:
            safe_run_win_hidden(f'taskkill /f /im {browser_name}.exe')
        except:
            pass

def get_available_browser():
    """Detect available browsers on Windows system"""
    browsers = {
        'chrome': [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
        ],
        'firefox': [
            r"C:\Program Files\Mozilla Firefox\firefox.exe",
            r"C:\Program Files (x86)\Mozilla Firefox\firefox.exe"
        ],
        'edge': [
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Windows\SystemApps\Microsoft.MicrosoftEdge_8wekyb3d8bbwe\MicrosoftEdge.exe"
        ]
    }
    
    for browser_name, paths in browsers.items():
        for path in paths:
            if os.path.exists(path):
                return browser_name, path
    
    return None, None

def browser_search_automation(url, query):
    """
    Windows browser automation with search functionality
    Supports Chrome, Firefox, and Edge browsers
    """
    if not SELENIUM_AVAILABLE:
        print("[ERROR] Selenium not installed! Using simple browser opening...")
        safe_run_win(f"start {url}")
        return
    
    browser_name, browser_path = get_available_browser()
    if not browser_name:
        print("[ERROR] No supported browser found! Using simple browser opening...")
        safe_run_win(f"start {url}")
        return
    
    try:
        print(f"[BROWSER] Using {browser_name} for automation...")
        
        # Setup browser driver based on available browser
        driver = None
        if browser_name == 'chrome':
            options = ChromeOptions()
            # options.add_argument('--headless')  # Uncomment for headless mode
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            driver = webdriver.Chrome(options=options)
        elif browser_name == 'firefox':
            options = FirefoxOptions()
            # options.add_argument('--headless')  # Uncomment for headless mode
            driver = webdriver.Firefox(options=options)
        elif browser_name == 'edge':
            options = EdgeOptions()
            # options.add_argument('--headless')  # Uncomment for headless mode
            driver = webdriver.Edge(options=options)
        
        if not driver:
            print("[ERROR] Failed to initialize browser driver")
            return
        
        # Navigate to URL
        driver.get(url)
        time.sleep(2)
        
        # Search automation based on website
        search_box = None
        if "duckduckgo" in url.lower():
            try:
                search_box = driver.find_element(By.NAME, "q")
            except:
                try:
                    search_box = driver.find_element(By.ID, "search_form_input_homepage")
                except:
                    print("[WARNING] Could not find DuckDuckGo search box")
        elif "google" in url.lower():
            try:
                search_box = driver.find_element(By.NAME, "q")
            except:
                try:
                    search_box = driver.find_element(By.CLASS_NAME, "gLFyf")
                except:
                    print("[WARNING] Could not find Google search box")
        elif "bing" in url.lower():
            try:
                search_box = driver.find_element(By.NAME, "q")
            except:
                try:
                    search_box = driver.find_element(By.ID, "sb_form_q")
                except:
                    print("[WARNING] Could not find Bing search box")
        elif "yandex" in url.lower():
            try:
                search_box = driver.find_element(By.NAME, "text")
            except:
                print("[WARNING] Could not find Yandex search box")
        
        # Perform search if search box found
        if search_box:
            search_box.clear()
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            print(f"[BROWSER] Performed search: '{query}' on {url}")
            
            # Wait for results to load
            print(f"[BROWSER] Waiting for search results...")
            time.sleep(5)  # Fixed 5 seconds for search results to load
            
            # Try to click on a search result
            try:
                # Different selectors for different search engines
                link_selectors = [
                    "a[data-testid='result-title-a']",  # DuckDuckGo
                    "h3 > a",                          # Google
                    ".b_algo h2 a",                    # Bing
                    ".Link_theme_normal"               # Yandex
                ]
                
                links = []
                for selector in link_selectors:
                    try:
                        links = driver.find_elements(By.CSS_SELECTOR, selector)
                        if links:
                            break
                    except:
                        continue
                
                # Filter visible links
                visible_links = [l for l in links if l.is_displayed()]
                if visible_links:
                    chosen = random.choice(visible_links[:5])  # Choose from top 5 results
                    href = chosen.get_attribute('href')
                    if href and href.startswith('http'):
                        print(f"[BROWSER] Clicking on result: {href}")
                        driver.get(href)
                        print(f"[BROWSER] Viewing page for 15 seconds...")
                        time.sleep(15)  # Fixed 15 seconds viewing time
                    else:
                        print("[BROWSER] No valid result links found")
                else:
                    print("[BROWSER] No visible result links found")
                    
            except Exception as e:
                print(f"[WARNING] Could not click search results: {e}")
        else:
            print(f"[BROWSER] No search performed, just opened: {url}")
            print(f"[BROWSER] Viewing page for 15 seconds...")
            time.sleep(15)  # Fixed 15 seconds viewing time
        
        driver.quit()
        print(f"[BROWSER] Browser window closed after 15 seconds")
        
        # Force kill all browser processes (app.kill() equivalent)
        kill_browser_processes(browser_name)
        
    except Exception as e:
        print(f"[ERROR] Browser automation failed: {e}")
        if 'driver' in locals() and driver:
            try:
                driver.quit()
            except:
                pass
        # Force kill browser processes even on error
        if 'browser_name' in locals():
            kill_browser_processes(browser_name)
        # Fallback to simple browser opening
        safe_run_win(f"start {url}")

def simple_browser_open(url):
    """Simple browser opening using human-like automation"""
    try:
        if not url.startswith("http://") and not url.startswith("https://"):
            url = "https://" + url
        print(f"[BROWSER] Redirecting to human-like browser automation for: {url}")
        human_like_browser_automation(url)
    except Exception as e:
        print(f"[ERROR] Failed to open browser: {e}")

def cleanup_onedrive_documents():
    r"""
    Delete all .docx and .xlsx files from C:\Users\[user]\OneDrive\Documents
    Called after automation is stopped or force stopped
    """
    try:
        import os
        import glob
        
        # Get the current user's OneDrive Documents path
        user_home = os.path.expanduser("~")
        onedrive_docs_path = os.path.join(user_home, "OneDrive", "Documents")
        
        if not os.path.exists(onedrive_docs_path):
            print(f"[CLEANUP] OneDrive Documents path not found: {onedrive_docs_path}")
            return
        
        print(f"[CLEANUP] Starting cleanup of OneDrive Documents: {onedrive_docs_path}")
        
        # Find all .docx and .xlsx files
        docx_files = glob.glob(os.path.join(onedrive_docs_path, "*.docx"))
        xlsx_files = glob.glob(os.path.join(onedrive_docs_path, "*.xlsx"))
        
        all_files = docx_files + xlsx_files
        
        if not all_files:
            print("[CLEANUP] No .docx or .xlsx files found to delete")
            return
        
        deleted_count = 0
        for file_path in all_files:
            try:
                os.remove(file_path)
                filename = os.path.basename(file_path)
                print(f"[CLEANUP] Deleted: {filename}")
                deleted_count += 1
            except OSError as e:
                filename = os.path.basename(file_path)
                print(f"[CLEANUP] Failed to delete {filename}: {e}")
        
        print(f"[CLEANUP] Cleanup completed. Deleted {deleted_count} files from OneDrive Documents")
        
    except Exception as e:
        print(f"[CLEANUP] Error during OneDrive Documents cleanup: {e}")

class UserHandlerWin:
    """Windows User Handler - Handles office automation and user-level tasks"""
    
    def work(self, params):
        """
        Return an action object for user-level automation
        
        Args:
            params: Configuration parameters containing actions
            
        Returns:
            dict: Action object with 'name' and 'run' keys
        """
        actions = params.get("actions", [])
        
        # Default Windows user actions
        default_actions = [
            {
                "name": "word_automation",
                "run": lambda: self._run_word_automation()
            },
            {
                "name": "excel_automation", 
                "run": lambda: self._run_excel_automation()
            },
            {
                "name": "browser_search",
                "run": lambda: self._run_browser_search()
            }
        ]
        
        # 50% chance to use config actions, 50% default actions
        if actions and random.random() < 0.5:
            action = random.choice(actions)
            return self._action_to_callable(action)
        else:
            return random.choice(default_actions)
    
    def _run_word_automation(self):
        """Execute Word automation"""
        try:
            print("[USER] Starting Microsoft Word automation...")
            iteration = random.randint(1, 10)
            Wordwin(iteration=iteration)
            print("[USER] Word automation completed")
        except Exception as e:
            print(f"[ERROR] Word automation failed: {e}")
    
    def _run_excel_automation(self):
        """Execute Excel automation"""
        try:
            print("[USER] Starting Microsoft Excel automation...")
            iteration = random.randint(1, 10)
            Excelwin(iteration=iteration)
            print("[USER] Excel automation completed")
        except Exception as e:
            print(f"[ERROR] Excel automation failed: {e}")
    
    def _run_browser_search(self):
        """Execute browser search automation"""
        search_sites = [
            "https://duckduckgo.com/",
            "https://www.google.com/",
            "https://www.bing.com/"
        ]
        
        url = random.choice(search_sites)
        human_like_browser_automation(url)
    
    def _action_to_callable(self, action):
        """Convert config action to callable action object"""
        if action.get("type") == "office":
            if "word" in action.get("name", "").lower():
                return {
                    "name": f"office: {action.get('name', 'word')}",
                    "run": lambda: self._run_word_automation()
                }
            elif "excel" in action.get("name", "").lower():
                return {
                    "name": f"office: {action.get('name', 'excel')}",
                    "run": lambda: self._run_excel_automation()
                }
        elif "url" in action and action["url"]:
            url = action["url"]
            return {
                "name": f"browse: {url}",
                "run": lambda: human_like_browser_automation(url)
            }
        
        # Fallback for unknown actions
        return {
            "name": action.get("name", "unknown_action"),
            "run": lambda: print(f"[USER] Executed: {action.get('description', 'Unknown action')}")
        }

class AdminHandlerWin:
    """Windows Admin Handler - Handles system administration tasks"""
    
    def work(self, params):
        """
        Return an action object for administrative tasks
        
        Args:
            params: Configuration parameters containing actions
            
        Returns:
            dict: Action object with 'name' and 'run' keys
        """
        actions = params.get("actions", [])
        
        # Windows administrative commands (using human-like execution)
        admin_commands = [
            {"name": "system_info", "run": lambda: human_like_command_execution("systeminfo")},
            {"name": "task_list", "run": lambda: human_like_command_execution("tasklist")},
            {"name": "network_config", "run": lambda: human_like_command_execution("ipconfig /all")},
            {"name": "disk_usage", "run": lambda: human_like_command_execution("wmic logicaldisk get caption,size,freespace")},
            {"name": "running_services", "run": lambda: human_like_command_execution("sc query")},
            {"name": "network_connections", "run": lambda: human_like_command_execution("netstat -an")},
            {"name": "admin_automation", "run": lambda: self._run_admin_automation()},
            {"name": "admin_browser_research", "run": lambda: self._run_admin_browser_research()}
        ]
        
        # 50% chance to use config actions, 50% default commands
        if actions and random.random() < 0.5:
            action = random.choice(actions)
            return self._action_to_callable(action)
        else:
            return random.choice(admin_commands)
    
    def _run_admin_automation(self):
        """Execute Windows admin automation"""
        try:
            print("[ADMIN] Starting Windows admin automation...")
            iteration = random.randint(1, 10)
            AdminWin(iteration=iteration)
            print("[ADMIN] Admin automation completed")
        except Exception as e:
            print(f"[ERROR] Admin automation failed: {e}")
    
    def _run_admin_browser_research(self):
        """Execute admin-related browser research"""
        admin_sites = [
            "https://docs.microsoft.com/",
            "https://technet.microsoft.com/",
            "https://www.bing.com/"
        ]
        
        url = random.choice(admin_sites)
        human_like_browser_automation(url)
    
    def _action_to_callable(self, action):
        """Convert config action to callable action object"""
        if action.get("type") == "system":
            return {
                "name": f"system: {action.get('name', 'admin')}",
                "run": lambda: self._run_admin_automation()
            }
        elif "url" in action and action["url"]:
            url = action["url"]
            return {
                "name": f"admin_browse: {url}",
                "run": lambda: human_like_browser_automation(url)
            }
        elif action.get("name"):
            return {
                "name": action.get("name"),
                "run": lambda: human_like_command_execution(action.get("name"))
            }
        else:
            return {
                "name": "unknown_admin_action",
                "run": lambda: print(f"[ADMIN] Executed: {action.get('description', 'Unknown admin action')}")
            }

class DevHandlerWin:
    """Windows Developer Handler - Handles development-related tasks"""
    
    def work(self, params):
        """
        Return an action object for development tasks
        
        Args:
            params: Configuration parameters containing actions
            
        Returns:
            dict: Action object with 'name' and 'run' keys
        """
        actions = params.get("actions", [])
        
        # Windows development commands (using human-like execution)
        dev_commands = [
            {"name": "git_status", "run": lambda: human_like_command_execution("git status")},
            {"name": "python_version", "run": lambda: human_like_command_execution("python --version")},
            {"name": "node_version", "run": lambda: human_like_command_execution("node --version")},
            {"name": "list_directory", "run": lambda: human_like_command_execution("dir")},
            {"name": "current_path", "run": lambda: human_like_command_execution("cd")},
            {"name": "pip_list", "run": lambda: human_like_command_execution("pip list")},
            {"name": "docker_ps", "run": lambda: human_like_command_execution("docker ps")},
            {"name": "dev_browser_research", "run": lambda: self._run_dev_browser_research()}
        ]
        
        # 50% chance to use config actions, 50% default commands
        if actions and random.random() < 0.5:
            action = random.choice(actions)
            return self._action_to_callable(action)
        else:
            return random.choice(dev_commands)
    
    def _run_dev_browser_research(self):
        """Execute development-related browser research"""
        dev_sites = [
            "https://stackoverflow.com/",
            "https://github.com/",
            "https://docs.python.org/",
            "https://developer.mozilla.org/",
            "https://www.google.com/"
        ]
        
        url = random.choice(dev_sites)
        human_like_browser_automation(url)
    
    def _action_to_callable(self, action):
        """Convert config action to callable action object"""
        if "url" in action and action["url"]:
            url = action["url"]
            return {
                "name": f"dev_browse: {url}",
                "run": lambda: human_like_browser_automation(url)
            }
        elif action.get("name"):
            return {
                "name": action.get("name"),
                "run": lambda: human_like_command_execution(action.get("name"))
            }
        else:
            return {
                "name": "unknown_dev_action",
                "run": lambda: print(f"[DEV] Executed: {action.get('description', 'Unknown dev action')}")
            }

# Backwards compatibility aliases
UserHandler = UserHandlerWin
AdminHandler = AdminHandlerWin

if __name__ == "__main__":
    # Test the new handler structure
    print("🧪 Testing enhanced Windows handlers with browser automation...")
    
    test_config = {
        "actions": [
            {"name": "word_automation", "type": "office"},
            {"name": "admin_commands", "type": "system"},
            {"url": "https://duckduckgo.com/", "name": "search_test"}
        ]
    }
    
    # Test browser detection
    browser_name, browser_path = get_available_browser()
    print(f"🌐 Available browser: {browser_name} at {browser_path}")
    print(f"🔧 Selenium available: {SELENIUM_AVAILABLE}")
    
    # Test User Handler
    user_handler = UserHandlerWin()
    user_action = user_handler.work(test_config)
    print(f"👤 User action: {user_action['name']}")
    
    # Test Admin Handler
    admin_handler = AdminHandlerWin()
    admin_action = admin_handler.work(test_config)
    print(f"🔧 Admin action: {admin_action['name']}")
    
    # Test Dev Handler
    dev_handler = DevHandlerWin()
    dev_action = dev_handler.work(test_config)
    print(f"💻 Dev action: {dev_action['name']}")
    
    print("✅ Enhanced handler tests completed!")

