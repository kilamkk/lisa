import subprocess
import random
import aiohttp
import asyncio
import os
import time
import csv
import logging
from io import StringIO

# Windows Event Log imports
try:
    import win32evtlog
    import win32api
    import win32evtlogutil
    import win32con
    import win32security
    WIN32_AVAILABLE = True
except ImportError:
    win32evtlog = None
    win32api = None 
    win32evtlogutil = None
    win32con = None
    win32security = None
    WIN32_AVAILABLE = False

# Additional imports for embedded modules
try:
    from pywinauto.application import Application
    from pywinauto.keyboard import send_keys
    PYWINAUTO_AVAILABLE = True
except ImportError:
    Application = None
    send_keys = None
    PYWINAUTO_AVAILABLE = False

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

def log_automation_security_event(process_name, action, details=""):
    """
    Log automation events to Windows Event Log (Security preferred, Application fallback)
    
    Args:
        process_name: Name of the automation process (should end with '_automation')
        action: Action being performed ('start', 'complete', 'error')  
        details: Additional details about the event
    """
    if not WIN32_AVAILABLE:
        print(f"[EVENT-LOG] win32api not available - {process_name}: {action}")
        return
    
    # Ensure process name ends with '_automation' for consistency
    if not process_name.endswith('_automation'):
        process_name = process_name + '_automation'
    
    # Create event message
    if details:
        message = f"LISA Agent Process: {process_name} - {action.upper()} - {details}"
    else:
        message = f"LISA Agent Process: {process_name} - {action.upper()}"
    
    # Event ID mapping for different actions
    event_ids = {
        'start': 1001,
        'complete': 1002, 
        'error': 1003
    }
    event_id = event_ids.get(action, 1000)
    
    # Try Security log first (requires admin privileges)
    try:
        win32evtlogutil.ReportEvent(
            "Security",     # Log name - Security log
            4688,           # Event ID 4688 - A new process has been created
            eventCategory=0,
            eventType=win32evtlog.EVENTLOG_INFORMATION_TYPE,
            strings=[message],
            data=None
        )
        print(f"[SECURITY-LOG] Logged to Security Event Log (ID 4688): {message}")
        return
        
    except Exception as security_error:
        # Security log failed, try Application log as fallback
        try:
            win32evtlogutil.ReportEvent(
                "Application",  # Log name - Application log (fallback)
                event_id,       # Custom event ID for LISA Agent
                eventCategory=0,
                eventType=win32evtlog.EVENTLOG_INFORMATION_TYPE,
                strings=[message],
                data=None
            )
            print(f"[EVENT-LOG] Logged to Application Event Log (ID {event_id}): {message}")
            if "Access is denied" in str(security_error):
                print(f"[EVENT-LOG] Note: Security log requires admin privileges. Using Application log instead.")
            return
            
        except Exception as app_error:
            print(f"[EVENT-LOG] Failed to write to both Security and Application Event Logs:")
            print(f"[EVENT-LOG] Security Error: {security_error}")
            print(f"[EVENT-LOG] Application Error: {app_error}")
            print(f"[EVENT-LOG] Event not logged: {message}")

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
    log_automation_security_event("command_automation", "start", f"Command: {cmd}")
    
    if not PYAUTOGUI_AVAILABLE:
        print("[ERROR] pyautogui not available! Falling back to safe_run_win...")
        safe_run_win(cmd, visible_window=True)
        log_automation_security_event("command_automation", "complete", f"Command executed via fallback: {cmd}")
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
        log_automation_security_event("command_automation", "complete", f"Command executed successfully: {cmd}")
        
    except Exception as e:
        print(f"[ERROR] Human-like command execution failed: {e}")
        print("[FALLBACK] Using safe_run_win instead...")
        safe_run_win(cmd, visible_window=True)
        log_automation_security_event("command_automation", "error", f"Command failed, used fallback: {cmd} - {str(e)}")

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
    log_automation_security_event("browser_automation", "start", f"URL: {url}")
    
    if not PYAUTOGUI_AVAILABLE:
        print("[ERROR] pyautogui not available! Falling back to simple browser opening...")
        simple_browser_open(url)
        log_automation_security_event("browser_automation", "complete", f"Browser opened via fallback: {url}")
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
        log_automation_security_event("browser_automation", "complete", f"Browser automation completed successfully: {url}")
        
    except Exception as e:
        print(f"[ERROR] Human-like browser automation failed: {e}")
        print("[FALLBACK] Using simple browser opening instead...")
        simple_browser_open(url)
        log_automation_security_event("browser_automation", "error", f"Browser automation failed, used fallback: {url} - {str(e)}")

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


def execute_activity_action_win(activity_name, action_data=None):
    """
    Windows equivalent of Linux execute_activity_action()
    Centralized activity dispatcher for Windows applications
    
    Args:
        activity_name: Name of the activity to execute
        action_data: Optional dictionary with action context data
    """
    if action_data is None:
        action_data = {}
    
    activity_lower = activity_name.lower()
    role = action_data.get("role", "user")
    
    print(f"[DISPATCHER] Executing activity: {activity_name} (role: {role})")
    
    try:
        # Microsoft Office Applications
        if "word" in activity_lower or "document" in activity_lower:
            handle_word_automation(action_data)
        elif "excel" in activity_lower or "spreadsheet" in activity_lower:
            handle_excel_automation(action_data)
        elif "powerpoint" in activity_lower or "presentation" in activity_lower:
            handle_powerpoint_automation(action_data)
            
        # Web Browser
        elif "browser" in activity_lower or "search" in activity_lower or "url" in activity_lower:
            handle_browser_automation(action_data)
            
        # Administrative Commands
        elif "admin" in activity_lower or "system" in activity_lower or "command" in activity_lower:
            handle_admin_command(action_data)
            
        # Development Tools
        elif "git" in activity_lower or "python" in activity_lower or "node" in activity_lower:
            handle_dev_command(action_data)
            
        # Documentation
        elif "documentation" in activity_lower or "doc" in activity_lower:
            handle_documentation_automation(action_data)
            
        # Fallback - try to execute as command
        else:
            print(f"[DISPATCHER] Unknown activity: {activity_name}, attempting as command")
            handle_generic_command(action_data)
            
    except Exception as e:
        print(f"[DISPATCHER] Error executing activity '{activity_name}': {e}")


def handle_word_automation(action_data):
    """Handle Microsoft Word automation"""
    try:
        print("[DISPATCHER] Starting Word automation...")
        iteration = random.randint(1, 10)
        
        # Check if this is documentation-related
        if "documentation" in action_data.get("name", "").lower():
            WordDocumentationWin(iteration=iteration)
        else:
            Wordwin(iteration=iteration)
            
        print("[DISPATCHER] Word automation completed")
    except Exception as e:
        print(f"[ERROR] Word automation failed: {e}")


def handle_excel_automation(action_data):
    """Handle Microsoft Excel automation"""
    try:
        print("[DISPATCHER] Starting Excel automation...")
        iteration = random.randint(1, 10)
        Excelwin(iteration=iteration)
        print("[DISPATCHER] Excel automation completed")
    except Exception as e:
        print(f"[ERROR] Excel automation failed: {e}")


def handle_powerpoint_automation(action_data):
    """Handle Microsoft PowerPoint automation (placeholder)"""
    print("[DISPATCHER] PowerPoint automation not yet implemented")
    # Placeholder for future PowerPoint automation


def handle_browser_automation(action_data):
    """Handle web browser automation"""
    try:
        url = action_data.get("url", "https://duckduckgo.com/")
        print(f"[DISPATCHER] Starting browser automation for: {url}")
        human_like_browser_automation(url)
        print("[DISPATCHER] Browser automation completed")
    except Exception as e:
        print(f"[ERROR] Browser automation failed: {e}")


def handle_admin_command(action_data):
    """Handle administrative command execution"""
    try:
        print("[DISPATCHER] Starting admin command automation...")
        iteration = random.randint(1, 10)
        AdminWin(iteration=iteration)
        print("[DISPATCHER] Admin command automation completed")
    except Exception as e:
        print(f"[ERROR] Admin command automation failed: {e}")


def handle_dev_command(action_data):
    """Handle development command execution"""
    try:
        command = action_data.get("name", "git status")
        print(f"[DISPATCHER] Executing development command: {command}")
        human_like_command_execution(command)
        print("[DISPATCHER] Development command completed")
    except Exception as e:
        print(f"[ERROR] Development command failed: {e}")


def handle_documentation_automation(action_data):
    """Handle documentation creation automation"""
    try:
        print("[DISPATCHER] Starting documentation automation...")
        iteration = random.randint(1, 10)
        WordDocumentationWin(iteration=iteration)
        print("[DISPATCHER] Documentation automation completed")
    except Exception as e:
        print(f"[ERROR] Documentation automation failed: {e}")


def handle_generic_command(action_data):
    """Handle generic command execution"""
    try:
        command = action_data.get("name", "echo Unknown command")
        print(f"[DISPATCHER] Executing generic command: {command}")
        human_like_command_execution(command)
        print("[DISPATCHER] Generic command completed")
    except Exception as e:
        print(f"[ERROR] Generic command failed: {e}")


# =============================================================================
# EMBEDDED SAMPLE DATA
# =============================================================================

# Sample text files for Word automation
SAMPLE_TEXTS = [
    """This is sample text file 1. When forty winters shall besiege thy brow,
And dig deep trenches in thy beauty's field,
Thy youth's proud livery, so gazed on now,
Will be a tattered weed of small worth held.
Then being asked where all thy beauty lies,
Where all the treasure of thy lusty days,
To say within thine own deep-sunken eyes
Were an all-eating shame and thriftless praise.
How much more praise deserved thy beauty's use
If thou couldst answer 'This fair child of mine
Shall sum my count, and make my old excuse',
Proving his beauty by succession thine.
This were to be new made when thou art old,
And see thy blood warm when thou feel'st it cold.""",

    """This is sample text file 2. What a piece of work is a man!
How noble in reason!
How infinite in faculty!
in form, in moving, how express and admirable!
in action how like an angel!
in apprehension how like a god!
the beauty of the world!
the paragon of animals!
And yet to me, what is this quintessence of dust?
man delights not me; no, nor woman neither,
though, by your smiling, you seem to say so.""",

    """THIS IS SAMPLE 3. O curse of marriage!

That we can call these delicate creatures ours,

And not their appetites! I had rather be a toad

And live upon the vapour of a dungeon

Than keep a corner in the thing I love

For others' uses."""
]

# Sample documentation texts for developer Word automation
DOCUMENTATION_TEXTS = [
    "API Documentation{ENTER}{ENTER}Overview:{ENTER}This document describes the REST API endpoints for the user authentication system.{ENTER}{ENTER}Authentication:{ENTER}All API requests require authentication using Bearer tokens.{ENTER}{ENTER}Endpoints:{ENTER}{ENTER}POST /api/auth/login{ENTER}Authenticates a user and returns an access token.{ENTER}{ENTER}Request Body:{ENTER}username: string{ENTER}password: string{ENTER}{ENTER}Response:{ENTER}access_token: string{ENTER}token_type: bearer{ENTER}expires_in: 3600{ENTER}{ENTER}GET /api/users/profile{ENTER}Returns the authenticated user's profile information.{ENTER}{ENTER}Headers:{ENTER}Authorization: Bearer access_token{ENTER}{ENTER}Response:{ENTER}id: integer{ENTER}username: string{ENTER}email: string{ENTER}created_at: datetime{ENTER}{ENTER}Error Handling:{ENTER}All endpoints return standard HTTP status codes. Error responses include:{ENTER}- 400: Bad Request{ENTER}- 401: Unauthorized{ENTER}- 404: Not Found{ENTER}- 500: Internal Server Error",

    "Database Schema Documentation{ENTER}{ENTER}Users Table{ENTER}{ENTER}Structure:{ENTER}CREATE TABLE users with the following fields:{ENTER}- id INTEGER PRIMARY KEY AUTOINCREMENT{ENTER}- username VARCHAR 50 UNIQUE NOT NULL{ENTER}- email VARCHAR 100 UNIQUE NOT NULL{ENTER}- password_hash VARCHAR 255 NOT NULL{ENTER}- created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP{ENTER}- updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP{ENTER}{ENTER}Relationships:{ENTER}- One-to-many with user_sessions{ENTER}- One-to-many with user_profiles{ENTER}{ENTER}Sessions Table{ENTER}{ENTER}Structure:{ENTER}CREATE TABLE user_sessions with the following fields:{ENTER}- id INTEGER PRIMARY KEY AUTOINCREMENT{ENTER}- user_id INTEGER NOT NULL{ENTER}- session_token VARCHAR 255 NOT NULL{ENTER}- expires_at TIMESTAMP NOT NULL{ENTER}- created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP{ENTER}- FOREIGN KEY user_id REFERENCES users id{ENTER}{ENTER}Indexes:{ENTER}- INDEX idx_session_token ON user_sessions session_token{ENTER}- INDEX idx_user_sessions ON user_sessions user_id{ENTER}{ENTER}Migration Notes:{ENTER}- Always backup database before running migrations{ENTER}- Test migrations on staging environment first{ENTER}- Use transactions for data consistency",

    "Software Requirements Specification{ENTER}{ENTER}1. Introduction{ENTER}{ENTER}1.1 Purpose{ENTER}This document specifies the functional and non-functional requirements for the Employee Management System EMS.{ENTER}{ENTER}1.2 Scope{ENTER}The EMS will provide a web-based interface for managing employee records, attendance tracking, and performance evaluations.{ENTER}{ENTER}2. Functional Requirements{ENTER}{ENTER}2.1 User Authentication{ENTER}- FR-001: System shall authenticate users via username and password{ENTER}- FR-002: System shall support role-based access control{ENTER}- FR-003: System shall maintain session security{ENTER}{ENTER}2.2 Employee Management{ENTER}- FR-004: System shall allow CRUD operations on employee records{ENTER}- FR-005: System shall validate employee data integrity{ENTER}- FR-006: System shall generate employee reports{ENTER}{ENTER}2.3 Attendance Tracking{ENTER}- FR-007: System shall record employee check-in and check-out times{ENTER}- FR-008: System shall calculate work hours automatically{ENTER}- FR-009: System shall flag attendance anomalies{ENTER}{ENTER}3. Non-Functional Requirements{ENTER}{ENTER}3.1 Performance{ENTER}- NFR-001: System response time shall not exceed 2 seconds{ENTER}- NFR-002: System shall support 100 concurrent users{ENTER}{ENTER}3.2 Security{ENTER}- NFR-003: All data shall be encrypted at rest{ENTER}- NFR-004: System shall log all user activities{ENTER}{ENTER}3.3 Usability{ENTER}- NFR-005: System shall be accessible via modern web browsers{ENTER}- NFR-006: Interface shall follow WCAG 2.1 guidelines"
]

# Sample CSV data for Excel automation
SAMPLE_CSV_DATA = [
    [
        ["Product Name","Jan'2018","April'2018","July'2018","October'2018"],
        ["ABC Mutton",2667.60,4013.10,4836.00,6087.90],
        ["Crab Meat",1768.41,1978.00,4412.32,1656.00],
        ["Camembert Pierrot",3182.40,4683.50,9579.50,3060.00],
        ["Ipoh Coffee",1398.40,4496.50,1196.00,3979.00],
        ["Hot Pepper Sauce",1347.36,2750.69,1375.62,3899.51],
        ["Hot Spiced Okra",1509.60,530.40,68.00,850.00],
        ["Mozzarella di Giovanni",1390.00,4488.20,3027.60,2697.00],
        ["Sir Rodney's Scones",1462.00,644.00,1733.00,1434.00],
        ["Steeleye Stout",1310.40,1368.00,1323.00,1273.50],
        ["Veggie-spread",3202.87,263.40,842.88,2590.10],
        ["Grand Total","=SUM{(}B2:B11{)}","=SUM{(}C2:C11{)}","=SUM{(}D2:D11{)}","=SUM{(}E2:E11{)}"]
    ],
    [
        ["Product","Q1","Q2","Q3","Q4"],
        ["Widget A",1000,1200,1500,1300],
        ["Widget B",2500,2300,2800,3000],
        ["Widget C",500,600,700,650],
        ["Gadget A",3200,3400,3100,3300],
        ["Gadget B",1800,1900,1700,2000],
        ["Grand Total","=SUM{(}B2:B6{)}","=SUM{(}C2:C6{)}","=SUM{(}D2:D6{)}","=SUM{(}E2:E6{)}"]
    ],
    [
        ["Item","Region North","Region South","Region East","Region West"],
        ["Alpha",550,650,750,850],
        ["Beta",1500,1600,1400,1700],
        ["Gamma",300,400,500,350],
        ["Delta",2100,2200,2300,2000],
        ["Epsilon",900,950,850,1000],
        ["Zeta",450,470,460,480],
        ["Eta",1100,1120,1140,1160],
        ["Theta",800,820,840,860],
        ["Iota",1300,1320,1340,1360],
        ["Kappa",700,720,740,760],
        ["Lambda",1400,1420,1440,1460],
        ["Mu",600,620,640,660],
        ["Grand Total","=SUM{(}B2:B13{)}","=SUM{(}C2:C13{)}","=SUM{(}D2:D13{)}","=SUM{(}E2:E13{)}"]
    ]
]

# =============================================================================
# EMBEDDED AUTOMATION CLASSES
# =============================================================================

class Wordwin:
    """Microsoft Word automation class with embedded sample texts"""
    
    def __init__(self, iteration=1):
        self.iteration = iteration
        document_text = random.choice(SAMPLE_TEXTS)
        log_automation_security_event("word_automation", "start", f"Iteration {iteration}")
        try:
            self.type_text_in_word(document_text)
            log_automation_security_event("word_automation", "complete", f"Document created successfully")
        except Exception as e:
            log_automation_security_event("word_automation", "error", f"Failed: {str(e)}")
            raise

    def type_text_in_word(self, document_text):
        if not PYWINAUTO_AVAILABLE:
            print("[ERROR] pywinauto not available! Cannot automate Word.")
            return
            
        # Default path for Word (Office 365/2016/2019/2021). Update if needed.
        word_paths = [
            r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
            r"C:\Program Files (x86)\Microsoft Office\root\Office16\WINWORD.EXE",
            r"C:\Program Files\Microsoft Office\Office16\WINWORD.EXE",
            r"C:\Program Files (x86)\Microsoft Office\Office16\WINWORD.EXE"
        ]

        word_path = None
        for path in word_paths:
            if os.path.exists(path):
                word_path = path
                break

        if word_path is None:
            raise FileNotFoundError("Microsoft Word executable not found. Please update the path in the script.")

        # Start Word
        app = Application(backend="uia").start(word_path)

        # Wait for Word to open
        app_window = app.window(title_re=".*Word.*")
        app_window.wait('visible', timeout=30)
        app_window.set_focus()

        # Press Enter to select the highlighted 'Blank document'
        app_window.type_keys('{ENTER}', set_foreground=True)

        # Wait for the new document to be ready
        new_doc_window = app.window(title_re=".*Word.*")
        new_doc_window.wait('visible', timeout=15)
        new_doc_window.set_focus()

        # Set pause for approximately 90 WPM (0.134 seconds per word, about 0.027 seconds per character for 5 chars/word)
        pause_per_char = 0.027

        # Try to find the document editing area and type the text
        try:
            print("Trying to find Edit control...")
            edit = new_doc_window.child_window(control_type="Edit")
            edit.wait('ready', timeout=10)
            edit.type_keys(document_text, with_spaces=True, pause=pause_per_char, set_foreground=True)
            print("Typed using Edit control.")
        except Exception as e:
            print(f"Edit control not found: {e}. Trying fallback.")
            # Fallback: send keys to the window
            new_doc_window.type_keys(document_text, with_spaces=True, pause=pause_per_char, set_foreground=True)
            print("Typed using fallback.")

        send_keys('^s')
        send_keys(f'Doc{self.iteration}')
        send_keys('{TAB}')
        send_keys('{ENTER}')
        send_keys('{DOWN}')
        send_keys('{ENTER}')
        for _ in range(3):
            send_keys('{TAB}')
        send_keys('{ENTER}')
        # Close the entire Word application (Alt+F4)
        app.kill()

        print("Text typed in new Word document.")


class WordDocumentationWin:
    """Microsoft Word automation class with embedded documentation texts"""
    
    def __init__(self, iteration=1):
        self.iteration = iteration
        document_text = random.choice(DOCUMENTATION_TEXTS)
        log_automation_security_event("documentation_automation", "start", f"Iteration {iteration}")
        try:
            self.type_text_in_word(document_text)
            log_automation_security_event("documentation_automation", "complete", f"Documentation created successfully")
        except Exception as e:
            log_automation_security_event("documentation_automation", "error", f"Failed: {str(e)}")
            raise

    def type_text_in_word(self, document_text):
        if not PYWINAUTO_AVAILABLE:
            print("[ERROR] pywinauto not available! Cannot automate Word.")
            return
            
        # Default path for Word (Office 365/2016/2019/2021). Update if needed.
        word_paths = [
            r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
            r"C:\Program Files (x86)\Microsoft Office\root\Office16\WINWORD.EXE",
            r"C:\Program Files\Microsoft Office\Office16\WINWORD.EXE",
            r"C:\Program Files (x86)\Microsoft Office\Office16\WINWORD.EXE"
        ]

        word_path = None
        for path in word_paths:
            if os.path.exists(path):
                word_path = path
                break

        if word_path is None:
            raise FileNotFoundError("Microsoft Word executable not found. Please update the path in the script.")

        # Start Word
        app = Application(backend="uia").start(word_path)

        # Wait for Word to open
        app_window = app.window(title_re=".*Word.*")
        app_window.wait('visible', timeout=30)
        app_window.set_focus()

        # Press Enter to select the highlighted 'Blank document'
        app_window.type_keys('{ENTER}', set_foreground=True)

        # Wait for the new document to be ready
        new_doc_window = app.window(title_re=".*Word.*")
        new_doc_window.wait('visible', timeout=15)
        new_doc_window.set_focus()

        # Set pause for approximately 90 WPM (0.134 seconds per word, about 0.027 seconds per character for 5 chars/word)
        pause_per_char = 0.027

        # Try to find the document editing area and type the text
        try:
            print("Trying to find Edit control...")
            edit = new_doc_window.child_window(control_type="Edit")
            edit.wait('ready', timeout=10)
            edit.type_keys(document_text, with_spaces=True, pause=pause_per_char, set_foreground=True)
            print("Typed using Edit control.")
        except Exception as e:
            print(f"Edit control not found: {e}. Trying fallback.")
            # Fallback: send keys to the window
            new_doc_window.type_keys(document_text, with_spaces=True, pause=pause_per_char, set_foreground=True)
            print("Typed using fallback.")

        send_keys('^s')
        send_keys(f'Documentation{self.iteration}')
        send_keys('{TAB}')
        send_keys('{ENTER}')
        send_keys('{DOWN}')
        send_keys('{ENTER}')
        for _ in range(3):
            send_keys('{TAB}')
        send_keys('{ENTER}')
        # Close the entire Word application (Alt+F4)
        app.kill()

        print("Text typed in new Word document.")


class Excelwin:
    """Microsoft Excel automation class with embedded sample CSV data"""
    
    def __init__(self, iteration=0):
        self.iteration = iteration
        self.data_table = random.choice(SAMPLE_CSV_DATA)
        log_automation_security_event("excel_automation", "start", f"Iteration {iteration}")
        try:
            self.type_data_in_excel()
            log_automation_security_event("excel_automation", "complete", f"Spreadsheet created successfully")
        except Exception as e:
            log_automation_security_event("excel_automation", "error", f"Failed: {str(e)}")
            raise

    def type_data_in_excel(self):
        if not PYWINAUTO_AVAILABLE:
            print("[ERROR] pywinauto not available! Cannot automate Excel.")
            return
            
        # Common paths for Microsoft Excel executable. Update if yours is different.
        excel_paths = [
            r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
            r"C:\Program Files (x86)\Microsoft Office\root\Office16\EXCEL.EXE",
            r"C:\Program Files\Microsoft Office\Office16\EXCEL.EXE",
            r"C:\Program Files (x86)\Microsoft Office\Office16\EXCEL.EXE"
        ]

        excel_path = None
        for path in excel_paths:
            if os.path.exists(path):
                excel_path = path
                break

        if excel_path is None:
            raise FileNotFoundError("Microsoft Excel executable not found. Please update the path in the script.")

        # Start Excel
        app = Application(backend="uia").start(excel_path)

        # Wait for the main Excel window to open and be ready
        app_window = app.window(title_re=".*Excel.*")
        app_window.wait('ready', timeout=30)
        app_window.set_focus()
        app_window.maximize()

        # Press Enter to select 'Blank workbook'
        app_window.type_keys('{ENTER}', set_foreground=True)
        
        # Wait for the new workbook window to be ready.
        # It may take a moment for the new window with a title like "Book1 - Excel" to appear.
        time.sleep(1) 
        new_doc_window = app.window(title_re=".*Excel.*")
        new_doc_window.wait('ready', timeout=20)
        new_doc_window.set_focus()

        # Type the data into the cells using keyboard navigation
        for row_data in self.data_table:
            for cell_data in row_data:
                new_doc_window.type_keys(str(cell_data), with_spaces=True, pause=0.01, set_foreground=True)
                new_doc_window.type_keys('{RIGHT}', set_foreground=True)
            # Move to the beginning of the next row
            new_doc_window.type_keys('{HOME}', set_foreground=True)
            new_doc_window.type_keys('{ENTER}', set_foreground=True)
        
        # Save the file: Ctrl+S, type filename, and Enter.
        new_doc_window.type_keys('^s')        
        send_keys(f'book{self.iteration}')
        for _ in range(5):
            send_keys('{TAB}')
        send_keys('{ENTER}')

        # Close the current workbook (Ctrl+W)
        new_doc_window.type_keys('^w')
        time.sleep(1)
        
        # Close Excel if it's the last window
        app.kill()

        print("Data entry in the new Excel document is complete.")


class AdminWin:
    """Administrative command automation class with embedded command list"""
    
    def __init__(self, iteration=1):
        self.iteration = iteration
        self.commands = [
            "systeminfo",
            "tasklist",
            "ipconfig /all",
            "netstat -an",
            "wmic logicaldisk get caption,size,freespace",
            "sc query wuauserv"
        ]
        log_automation_security_event("admin_command_automation", "start", f"Iteration {iteration}")
        try:
            self.open_terminal_and_execute()
            log_automation_security_event("admin_command_automation", "complete", f"Admin command executed successfully")
        except Exception as e:
            log_automation_security_event("admin_command_automation", "error", f"Failed: {str(e)}")
            raise

    def open_terminal_and_execute(self):
        """Opens a terminal and executes a random administrative command using human-like automation"""
        command = random.choice(self.commands)
        print(f"[ADMIN] Iteration {self.iteration}: Executing command: '{command}'")

        try:
            # Use the human-like command execution pattern
            human_like_command_execution(command)
        except Exception as e:
            print(f"[ERROR] An unexpected error occurred while executing '{command}': {e}")

# =============================================================================
# HANDLER CLASSES
# =============================================================================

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
        """Convert config action to callable action object using centralized dispatcher"""
        if "name" in action and action["name"]:
            action_data = {
                "name": action["name"],
                "url": action.get("url"),
                "role": "user",
                "type": action.get("type"),
                "description": action.get("description")
            }
            
            return {
                "name": f"execute {action['name']}",
                "run": lambda: execute_activity_action_win(action["name"], action_data)
            }
        else:
            return {
                "name": "unknown_action",
                "run": lambda: print(f"[USER] Unknown action: {action}")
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
        """Convert config action to callable action object using centralized dispatcher"""
        if "name" in action and action["name"]:
            action_data = {
                "name": action["name"],
                "url": action.get("url"),
                "role": "admin",
                "type": action.get("type"),
                "description": action.get("description")
            }
            
            return {
                "name": f"execute {action['name']}",
                "run": lambda: execute_activity_action_win(action["name"], action_data)
            }
        else:
            return {
                "name": "unknown_admin_action",
                "run": lambda: print(f"[ADMIN] Unknown action: {action}")
            }

class DevHandlerWin:
    """
    Windows Developer Handler - Handles development-related tasks
    
    Filters config actions to only include dev-appropriate ones:
    - URL-based actions for browser research
    - Excludes office and system admin actions  
    - Includes dev-specific actions by name
    """
    
    def work(self, params):
        """
        Return an action object for development tasks
        
        Args:
            params: Configuration parameters containing actions
            
        Returns:
            dict: Action object with 'name' and 'run' keys
        """
        actions = params.get("actions", [])
        
        # Filter actions to only include dev-appropriate ones (URLs for research, no office/system actions)
        dev_appropriate_actions = []
        for action in actions:
            # Include actions with URLs (for browser research)
            if "url" in action and action["url"]:
                dev_appropriate_actions.append(action)
            # Exclude office and system admin actions explicitly
            elif action.get("type") in ["office", "system"]:
                continue  # Skip office automation and system admin tasks
            # Include actions that sound dev-related
            elif action.get("name", "").lower() in ["documentation_lookup", "tech_news", "search_research"]:
                dev_appropriate_actions.append(action)
        
        # Windows development commands (command line only)
        dev_commands = [
            {"name": "git_status", "run": lambda: human_like_command_execution("git status")},
            {"name": "python_version", "run": lambda: human_like_command_execution("python --version")},
            {"name": "node_version", "run": lambda: human_like_command_execution("node --version")},
            {"name": "list_directory", "run": lambda: human_like_command_execution("dir")},
            {"name": "current_path", "run": lambda: human_like_command_execution("cd")},
            {"name": "pip_list", "run": lambda: human_like_command_execution("pip list")},
            {"name": "docker_ps", "run": lambda: human_like_command_execution("docker ps")},
        ]
        
        # Developer processes (non-command automation)
        dev_processes = [
            {"name": "dev_browser_research", "run": lambda: self._run_dev_browser_research()},
            {"name": "documentation_automation", "run": lambda: self._run_documentation_automation()}
        ]
        
        # Combine all dev activities
        all_dev_activities = dev_commands + dev_processes
        
        # 33% chance config actions, 33% commands, 34% processes
        rand = random.random()
        if dev_appropriate_actions and rand < 0.33:
            action = random.choice(dev_appropriate_actions)
            return self._action_to_callable(action)
        elif rand < 0.66:
            return random.choice(dev_commands)
        else:
            return random.choice(dev_processes)
    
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
    
    def _run_documentation_automation(self):
        """Execute Word documentation automation"""
        try:
            print("[DEV] Starting documentation automation in Word...")
            iteration = random.randint(1, 10)
            WordDocumentationWin(iteration=iteration)
            print("[DEV] Documentation automation completed")
        except Exception as e:
            print(f"[ERROR] Documentation automation failed: {e}")
    
    def _action_to_callable(self, action):
        """Convert config action to callable action object using centralized dispatcher"""
        if "name" in action and action["name"]:
            action_data = {
                "name": action["name"],
                "url": action.get("url"),
                "role": "dev",
                "type": action.get("type"),
                "description": action.get("description")
            }
            
            return {
                "name": f"execute {action['name']}",
                "run": lambda: execute_activity_action_win(action["name"], action_data)
            }
        else:
            return {
                "name": "unknown_dev_action",
                "run": lambda: print(f"[DEV] Unknown action: {action}")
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

