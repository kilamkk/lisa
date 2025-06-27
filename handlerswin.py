import subprocess
import random
import aiohttp
import asyncio
import os
import time
from wordwin.wordwin import Wordwin
from excelwin.excelwin import Excelwin
from adminwin.adminwin import AdminWin

class UserHandler:

    def __init__(self, iteration=1):
        # MICROSOFT WORD AUTOMATION'''
        Wordwin(iteration=iteration)

        # MICROSOFT EXCEL AUTOMATION
        # Execute Excel automation after Word
        Excelwin(iteration=iteration)

class AdminHandler:

    def __init__(self, iteration=1):
        # WINDOWS ADMIN COMMANDS AUTOMATION'''
        AdminWin(iteration=iteration)

if __name__ == "__main__":
    for i in range(1, 2):
        UserHandler(iteration=i)
        AdminHandler(iteration=i)
        time.sleep(2) # Add a small delay between runs

