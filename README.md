# Windows Automation Agent

This project provides a framework for automating tasks on Windows, such as interacting with applications like Microsoft Word and Excel, running administrative commands, and browsing the web - all using human-like interaction patterns.

## How it Works

The agent uses a combination of `pywinauto` and `pyautogui` to control the GUI and simulate user input. The main entry point is `handlerswin.py`, which orchestrates the different automation modules.

-   `adminwin`: Handles administrative tasks like running command prompt commands.
-   `wordwin`: Handles automation of Microsoft Word.
-   `excelwin`: Handles automation of Microsoft Excel.

## Dependencies

### System Requirements

- **Operating System**: Windows 10 or later
- **Python**: 3.8 or later
- **Microsoft Office**: Word and Excel (Office 365, 2016, 2019, or 2021)
- **Web Browser**: Microsoft Edge (for browser automation)

### Required Python Packages

Install the required packages using pip:

```bash
pip install pywinauto pyautogui selenium psutil aiohttp
```

Or install from the main project requirements file:

```bash
pip install -r ../../requirements.txt
```

#### Core Dependencies

- **`pywinauto`** - Windows application automation for Word and Excel
- **`pyautogui`** - Keyboard and mouse automation for human-like interactions
- **`selenium`** - Web browser automation (requires browser drivers)
- **`psutil`** - Process management and system monitoring
- **`aiohttp`** - Asynchronous HTTP client for web requests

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
   pip install -r ../../requirements.txt
   ```

3. **Install pywinauto** (if not included in requirements):
   ```bash
   pip install pywinauto
   ```

4. **Verify Microsoft Office installation**:
   - Ensure Word and Excel are installed and accessible
   - The agent will automatically detect Office installation paths

5. **Configure the agent**:
   ```bash
   cp config.json.example config.json  # If available
   # Edit config.json with your settings
   ```

6. **Test the installation**:
   ```bash
   python mainwin.py --test
   ```

### Troubleshooting Dependencies

#### Common Issues

1. **Microsoft Office not found**:
   - Verify Office installation path in the error message
   - Update paths in `wordwin.py` and `excelwin.py` if needed

2. **pywinauto backend errors**:
   - Ensure Windows UI Automation is enabled
   - Try running as administrator for system-level automation

3. **pyautogui failsafe activation**:
   - Move mouse to top-left corner to stop automation
   - Disable failsafe with `pyautogui.FAILSAFE = False` (not recommended)

4. **Browser automation failures**:
   - Ensure Microsoft Edge is installed
   - Update browser drivers if using Selenium directly

#### Version Compatibility

| Component | Minimum Version | Recommended Version |
|-----------|----------------|-------------------|
| Python | 3.8 | 3.11+ |
| pywinauto | 0.6.0 | Latest |
| pyautogui | 0.9.50 | Latest |
| selenium | 4.0.0 | Latest |
| Microsoft Office | 2016 | Office 365 |
| Windows | 10 | 11 |

## Human-Like Automation Features

The agent now includes realistic human-like automation patterns that simulate actual user behavior:

### Command Execution
Commands now follow a realistic pattern:
1. Press Windows key (start)
2. Type "cmd"
3. Press Enter
4. Wait 1 second for command prompt to open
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

### Testing the Features
- Run `python test_human_browser.py` to test browser automation
- All command and browser automation in the behavior system now uses these patterns automatically

## Adding a New Custom Process

For more complex automations, it's best to create a new module for your custom process. This keeps the code organized and easy to maintain.

Here's how to add a new custom process, for example, to launch and interact with Telegram:

1.  **Create a new folder** for your custom process. For example, `telegramwin/`.

2.  **Create a Python file** inside the new folder (e.g., `telegramwin/telegramwin.py`). Inside this file, create a class for your automation logic.

    ```python
    # telegramwin/telegramwin.py
    import pyautogui
    import time

    class TelegramWin:
        def __init__(self, iteration=1):
            self.iteration = iteration
            # Add your automation logic here
            self.launch_telegram()

        def launch_telegram(self):
            pyautogui.press('win')
            time.sleep(1)
            pyautogui.typewrite('telegram')
            time.sleep(1)
            pyautogui.press('enter')
            # ... add more interactions here
    ```

3.  **Integrate your new module** into `handlerswin.py`. You can add it to an existing handler class (`UserHandler` or `AdminHandler`) or create a new one.

    -   First, import your new class at the top of `handlerswin.py`:
        ```python
        from telegramwin.telegramwin import TelegramWin
        ```
    -   Then, instantiate your class within a handler. For example, in `UserHandler`:
        ```python
        class UserHandler:
            def __init__(self, iteration=1):
                # ... existing code ...
                # Add your new process
                TelegramWin(iteration=iteration)
        ```

Now, when the `UserHandler` is initialized, it will also run your Telegram automation.

## Adding New Files

### For Word (`wordwin`)

To add a new text file that the `wordwin` module can use:

1.  Add your new `.txt` file (e.g., `sample4.txt`) to the `wordwin/` directory.
2.  Open `wordwin/wordwin.py`.
3.  Add the name of your new file to the `sample_files` list:

    ```python
    sample_files = ["sample1.txt", "sample2.txt", "sample3.txt", "sample4.txt"]
    ```

### For Excel (`excelwin`)

To add a new CSV file that the `excelwin` module can use:

1.  Simply add your new `.csv` file to the `excelwin/` directory.

The script automatically detects all `.csv` files in that directory.

## Handling Special Characters

When sending keyboard input using `pywinauto` or `pyautogui`, some characters have special meanings and need to be handled correctly.

### `pywinauto.keyboard.send_keys`

The `send_keys` method (used in `wordwin` and `excelwin`) interprets characters like `(`, `)`, `+`, `^`, and `%` as special characters for shortcuts. To type these characters literally, you must wrap them in curly braces `{}`.

**Examples:**

-   To type `(hello)`, you would use: `send_keys('{(}hello{)}')`
-   To type `1+1=2`, you would use: `send_keys('1{+}1=2')`
-   To type a path `C:\Users\(test)`, you would use `send_keys('C:\\Users\\{(}test{)}')`

For a full list of special characters and keys, refer to the `pywinauto` documentation.

### `pyautogui.typewrite`

The `typewrite` function (used in `adminwin`) can type string arguments. It does not have the same special character complexity as `pywinauto`. However, `pyautogui` has a separate `press` function for pressing special keys (e.g., `'enter'`, `'shift'`, `'ctrl'`).

For more details, refer to the `pyautogui` documentation.
