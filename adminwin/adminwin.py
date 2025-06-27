import subprocess
import random
import logging
import pyautogui
import time
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class AdminWin:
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
        self.open_terminal_and_execute()

    def open_terminal_and_execute(self):
        """
        Opens a terminal and executes a random administrative command by simulating typing.
        """
        command = random.choice(self.commands)
        logging.info(f"Iteration {self.iteration}: Opening terminal to execute command: '{command}'")

        try:
            # Open Command Prompt
            pyautogui.press('win')
            time.sleep(1)
            pyautogui.typewrite('cmd')
            time.sleep(1)
            pyautogui.press('enter')
            time.sleep(2)  # Wait for cmd to open

            # Type the command
            pyautogui.typewrite(command, interval=0.1)
            pyautogui.press('enter')
            time.sleep(5)  # Wait for command to execute and show output

            # Close the terminal
            pyautogui.typewrite('exit()', interval=0.1)
            pyautogui.press('enter')

        except Exception as e:
            logging.error(f"An unexpected error occurred while executing '{command}': {e}")
