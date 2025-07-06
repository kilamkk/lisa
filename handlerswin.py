import subprocess
import random
import aiohttp
import asyncio
import os
import time
from wordwin.wordwin import Wordwin
from excelwin.excelwin import Excelwin
from adminwin.adminwin import AdminWin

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

def safe_run_win(cmd, shell=True):
    """Windows-equivalent of Linux safe_run function"""
    try:
        print(f"[LOG] Running Windows command: {cmd}")
        if isinstance(cmd, str):
            result = subprocess.run(cmd, shell=shell, check=True, capture_output=True, text=True)
        else:
            result = subprocess.run(cmd, shell=shell, check=True, capture_output=True, text=True)
        print(f"[LOG] Command completed with code: {result.returncode}")
        if result.stdout:
            print(f"[OUTPUT] {result.stdout.strip()}")
    except Exception as e:
        print(f"[ERROR] Error executing {cmd}: {e}")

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
            
            # Wait for results
            time.sleep(random.randrange(3, 8))
            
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
                        time.sleep(random.randrange(5, 15))
                    else:
                        print("[BROWSER] No valid result links found")
                else:
                    print("[BROWSER] No visible result links found")
                    
            except Exception as e:
                print(f"[WARNING] Could not click search results: {e}")
        else:
            print(f"[BROWSER] No search performed, just opened: {url}")
            time.sleep(random.randrange(5, 10))
        
        driver.quit()
        print(f"[BROWSER] Browser automation completed")
        
    except Exception as e:
        print(f"[ERROR] Browser automation failed: {e}")
        if 'driver' in locals() and driver:
            try:
                driver.quit()
            except:
                pass
        # Fallback to simple browser opening
        safe_run_win(f"start {url}")

def simple_browser_open(url):
    """Simple browser opening using Windows start command"""
    try:
        if not url.startswith("http://") and not url.startswith("https://"):
            url = "https://" + url
        safe_run_win(f"start {url}")
        print(f"[BROWSER] Opened {url} in default browser")
    except Exception as e:
        print(f"[ERROR] Failed to open browser: {e}")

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
        
        search_queries = [
            "Windows automation tools",
            "Microsoft Office automation",
            "Python selenium tutorial",
            "Business productivity software",
            "Office 365 features"
        ]
        
        url = random.choice(search_sites)
        query = random.choice(search_queries)
        browser_search_automation(url, query)
    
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
                "run": lambda: simple_browser_open(url)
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
        
        # Windows administrative commands
        admin_commands = [
            {"name": "system_info", "run": lambda: safe_run_win("systeminfo")},
            {"name": "task_list", "run": lambda: safe_run_win("tasklist")},
            {"name": "network_config", "run": lambda: safe_run_win("ipconfig /all")},
            {"name": "disk_usage", "run": lambda: safe_run_win("wmic logicaldisk get caption,size,freespace")},
            {"name": "running_services", "run": lambda: safe_run_win("sc query")},
            {"name": "network_connections", "run": lambda: safe_run_win("netstat -an")},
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
        
        admin_searches = [
            "Windows Server administration",
            "PowerShell automation",
            "Active Directory management",
            "Windows security best practices",
            "System monitoring tools"
        ]
        
        url = random.choice(admin_sites)
        query = random.choice(admin_searches)
        browser_search_automation(url, query)
    
    def _action_to_callable(self, action):
        """Convert config action to callable action object"""
        if action.get("type") == "system":
            return {
                "name": f"system: {action.get('name', 'admin')}",
                "run": lambda: self._run_admin_automation()
            }
        elif "url" in action and action["url"]:
            url = action["url"]
            admin_searches = [
                "Windows administration",
                "System management",
                "Server configuration",
                "Network troubleshooting"
            ]
            query = random.choice(admin_searches)
            return {
                "name": f"admin_browse: {url}",
                "run": lambda: browser_search_automation(url, query)
            }
        elif action.get("name"):
            return {
                "name": action.get("name"),
                "run": lambda: safe_run_win(action.get("name"))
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
        
        # Windows development commands
        dev_commands = [
            {"name": "git_status", "run": lambda: safe_run_win("git status")},
            {"name": "python_version", "run": lambda: safe_run_win("python --version")},
            {"name": "node_version", "run": lambda: safe_run_win("node --version")},
            {"name": "list_directory", "run": lambda: safe_run_win("dir")},
            {"name": "current_path", "run": lambda: safe_run_win("cd")},
            {"name": "open_vscode", "run": lambda: safe_run_win("code .")},
            {"name": "pip_list", "run": lambda: safe_run_win("pip list")},
            {"name": "docker_ps", "run": lambda: safe_run_win("docker ps")},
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
        
        dev_searches = [
            "Python automation selenium",
            "Windows development tools",
            "JavaScript frameworks",
            "API integration best practices",
            "Docker container deployment",
            "Git workflow optimization"
        ]
        
        url = random.choice(dev_sites)
        query = random.choice(dev_searches)
        browser_search_automation(url, query)
    
    def _action_to_callable(self, action):
        """Convert config action to callable action object"""
        if "url" in action and action["url"]:
            url = action["url"]
            dev_searches = [
                "Python programming",
                "Software development",
                "Web development frameworks",
                "API documentation",
                "DevOps automation"
            ]
            query = random.choice(dev_searches)
            return {
                "name": f"dev_browse: {url}",
                "run": lambda: browser_search_automation(url, query)
            }
        elif action.get("name"):
            return {
                "name": action.get("name"),
                "run": lambda: safe_run_win(action.get("name"))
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

