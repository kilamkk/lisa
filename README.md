# Windows Automation Agent

This project provides a comprehensive framework for automating tasks on Windows, including Microsoft Office applications, administrative commands, web browsing, and developer documentation - all using human-like interaction patterns and comprehensive event logging.

## How it Works

The agent uses a combination of `pywinauto`, `pyautogui`, and `selenium` to control the GUI and simulate realistic user input. The system is built around role-based handlers that provide different automation capabilities based on the configured user role.

### Core Components

- **`mainwin.py`**: Main entry point and configuration loader
- **`behaviourwin.py`**: Behavior orchestration and work hour management
- **`handlerswin.py`**: Role-based automation handlers and classes
- **`agent_config.json`**: Configuration file for roles, schedules, and actions

### Role-Based Handlers

- **`UserHandlerWin`**: Office automation (Word, Excel) and basic web browsing
- **`AdminHandlerWin`**: System administration commands and IT tasks
- **`DevHandlerWin`**: Development commands, code research, and technical documentation

### Automation Classes

- **`Wordwin`**: Microsoft Word document automation
- **`Excelwin`**: Microsoft Excel spreadsheet automation  
- **`WordDocumentationWin`**: Technical documentation creation in Word
- **`AdminWin`**: Administrative command automation

## Dependencies

### System Requirements

- **Operating System**: Windows 10 or later
- **Python**: 3.8 or later
- **Microsoft Office**: Word and Excel (Office 365, 2016, 2019, or 2021)
- **Web Browser**: Microsoft Edge (for browser automation)
- **Administrator Rights**: Optional (for Security Event Log access)

### Required Python Packages

Install the required packages using pip:

```bash
pip install pywinauto pyautogui selenium psutil aiohttp pywin32
```

Or install from the requirements file:

```bash
pip install -r requirements.txt
```

#### Core Dependencies

- **`pywinauto`** - Windows application automation for Word and Excel
- **`pyautogui`** - Keyboard and mouse automation for human-like interactions
- **`selenium`** - Web browser automation (requires browser drivers)
- **`psutil`** - Process management and system monitoring
- **`aiohttp`** - Asynchronous HTTP client for web requests
- **`pywin32`** - **NEW**: Windows API access for Event Viewer logging

#### Optional Dependencies

- **Browser Drivers**: For advanced web automation
  - ChromeDriver (for Chrome)
  - GeckoDriver (for Firefox)
  - EdgeDriver (for Edge - usually auto-installed)

### Installation Instructions

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd LISA-roma/agent/agent-windows
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify Microsoft Office installation**:
   - Ensure Word and Excel are installed and accessible
   - The agent will automatically detect Office installation paths

4. **Configure the agent**:
   ```bash
   cp agent_config.json.example agent_config.json  # If available
   # Edit agent_config.json with your settings
   ```

5. **Test the installation**:
   ```bash
   python mainwin.py --test
   ```

## Configuration

The agent uses `agent_config.json` for configuration. Key settings include:

### Basic Settings
```json
{
  "employee_id": 1,
  "role": "dev",
  "work_start_time": "09:00:00",
  "work_end_time": "23:00:00",
  "activity_rate": 0.8
}
```

### Role Options
- **`"user"`**: Office automation (Word, Excel) and web browsing
- **`"admin"`**: System administration commands and IT tasks
- **`"dev"`**: Development commands, research, and documentation

### Actions Configuration
```json
{
  "actions": [
    {
      "id": 1,
      "name": "word_automation",
      "type": "office",
      "description": "Microsoft Word document automation"
    },
    {
      "id": 4,
      "name": "search_research",
      "url": "https://duckduckgo.com/",
      "description": "Browser search automation"
    }
  ]
}
```

## Windows Event Viewer Logging

**NEW FEATURE**: All automation processes are now logged to Windows Event Viewer for comprehensive monitoring and auditing.

### Event Logging Features

- **Automatic Logging**: Every automation process is logged with start, complete, and error events
- **Dual Fallback**: Attempts Security log first, falls back to Application log
- **Process Tracking**: All processes end with "_automation" for easy filtering
- **Detailed Information**: Includes iteration numbers, commands, URLs, and error details

### Event Log Locations

#### Security Log (Requires Admin Rights)
- **Location**: Windows Logs → Security
- **Event ID**: 4688 (Process Creation)
- **Filter**: Search for "LISA Agent Process"

#### Application Log (Standard Access)
- **Location**: Windows Logs → Application  
- **Event IDs**: 1001 (Start), 1002 (Complete), 1003 (Error)
- **Filter**: Search for "LISA Agent Process"

### Logged Processes

- `word_automation` - Microsoft Word document creation
- `excel_automation` - Microsoft Excel spreadsheet creation
- `documentation_automation` - Technical documentation creation
- `admin_command_automation` - Administrative command execution
- `command_automation` - Development command execution
- `browser_automation` - Web browser automation

### Example Log Entries
```
LISA Agent Process: word_automation - START - Iteration 1
LISA Agent Process: word_automation - COMPLETE - Document created successfully
LISA Agent Process: command_automation - START - Command: git status
LISA Agent Process: browser_automation - COMPLETE - Browser automation completed successfully: https://stackoverflow.com
```

## Human-Like Automation Features

The agent includes realistic human-like automation patterns that simulate actual user behavior:

### Command Execution
Commands follow a realistic pattern:
1. Press Windows key (start)
2. Type "cmd"
3. Press Enter
4. Wait 3 seconds for command prompt to open
5. Type the command and press Enter
6. Wait 5 seconds to view output
7. Type "exit()" to close

### Browser Automation
Web browsing follows a human-like process:
1. Press Windows key (start)
2. Type "edge"
3. Press Enter
4. Wait for browser to open
5. Type the website URL manually
6. Press Enter to navigate
7. Wait 15 seconds to view the page
8. Close Edge with Alt+F4

### Office Automation
- **Word**: Types at human-like speed (90 WPM)
- **Excel**: Navigates cells with keyboard shortcuts
- **Documentation**: Creates technical documents with proper formatting

## Role-Based Automation

### User Role Features
- Microsoft Word document automation
- Microsoft Excel spreadsheet automation  
- Basic web browsing and research
- Office productivity tasks

### Admin Role Features
- System information commands (`systeminfo`, `tasklist`)
- Network diagnostics (`ipconfig`, `netstat`)
- Service management (`sc query`)
- Administrative web research
- System monitoring tasks

### Developer Role Features
- **Development Commands**: `git status`, `python --version`, `node --version`
- **Directory Operations**: `dir`, `cd`, `pip list`
- **Container Management**: `docker ps`
- **Technical Documentation**: Creates API docs, database schemas, requirements specifications
- **Research Browsing**: StackOverflow, GitHub, documentation sites
- **Filtered Actions**: Only dev-appropriate config actions (excludes office/system tasks)

## New Documentation Automation

**NEW FEATURE**: Developers can now create technical documentation automatically.

### Documentation Types
- **API Documentation**: REST endpoints, authentication, error handling
- **Database Schema**: Table structures, relationships, indexes
- **Requirements Specifications**: Functional and non-functional requirements

### Features
- Uses realistic technical content
- Saves with "Documentation" prefix
- Integrates with role-based filtering
- Includes proper formatting and structure

## Troubleshooting

### Common Issues

1. **Microsoft Office not found**:
   - Verify Office installation path in the error message
   - Update paths in automation classes if needed

2. **Event Log Permission Denied**:
   - Security log requires administrator rights
   - Agent automatically falls back to Application log
   - Run as administrator for full Security log access

3. **pywinauto backend errors**:
   - Ensure Windows UI Automation is enabled
   - Try running as administrator for system-level automation

4. **pyautogui failsafe activation**:
   - Move mouse to top-left corner to stop automation
   - Disable failsafe with `pyautogui.FAILSAFE = False` (not recommended)

5. **Browser automation failures**:
   - Ensure Microsoft Edge is installed
   - Update browser drivers if using Selenium directly

### Version Compatibility

| Component | Minimum Version | Recommended Version |
|-----------|----------------|-------------------|
| Python | 3.8 | 3.11+ |
| pywinauto | 0.6.0 | Latest |
| pyautogui | 0.9.50 | Latest |
| selenium | 4.0.0 | Latest |
| pywin32 | 306 | Latest |
| Microsoft Office | 2016 | Office 365 |
| Windows | 10 | 11 |

## Running the Agent

### Normal Operation
```bash
python mainwin.py
```

### Test Mode
```bash
python mainwin.py --test
```

### Help
```bash
python mainwin.py --help
```

## Compilation

To compile the agent into a standalone executable:

```bash
# PowerShell
.\compile.ps1 mainwin.py

# Command Prompt
python -m nuitka --onefile --include-data-files=agent_config.json=agent_config.json mainwin.py
```

## Security Considerations

- Event logging provides comprehensive audit trails
- Role-based access controls limit automation scope
- Automatic cleanup of generated Office documents
- Graceful handling of permission issues
- Fallback mechanisms for restricted environments

## Adding Custom Processes

For more complex automations, create new modules following the existing pattern:

1. **Create automation class** with proper event logging
2. **Add to appropriate handler** based on role
3. **Include in configuration** actions if needed
4. **Test with different privilege levels**

Example:
```python
class CustomAutomation:
    def __init__(self, iteration=1):
        log_automation_security_event("custom_automation", "start", f"Iteration {iteration}")
        try:
            self.execute_automation()
            log_automation_security_event("custom_automation", "complete", "Success")
        except Exception as e:
            log_automation_security_event("custom_automation", "error", f"Failed: {str(e)}")
            raise
```

## Special Characters and Formatting

When working with automation input, be aware of special character handling:

### pywinauto.keyboard.send_keys
- Characters like `(`, `)`, `+`, `^`, `%` need curly braces: `{(}`, `{+}`
- For documentation text, use `{ENTER}` for line breaks

### pyautogui.typewrite
- Generally handles special characters directly
- Use separate `press()` function for special keys

This ensures proper formatting in both Office applications and command line interfaces.
