# Windows Automation Agent

This project provides a framework for automating tasks on Windows, such as interacting with applications like Microsoft Word and Excel, and running administrative commands.

## How it Works

The agent uses a combination of `pywinauto` and `pyautogui` to control the GUI and simulate user input. The main entry point is `handlerswin.py`, which orchestrates the different automation modules.

-   `adminwin`: Handles administrative tasks like running command prompt commands.
-   `wordwin`: Handles automation of Microsoft Word.
-   `excelwin`: Handles automation of Microsoft Excel.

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
