# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import time
import json
import subprocess
from fastapi import FastAPI
app = FastAPI()

data = {
        'id': '1',
        'role': 'dev',
        'time': '18:08:20'    
        }

class LinuxAgent:
    def __init__(self, data):
        self.id = data['id']
        self.role = data['role']
        print(self.role)
    def startActivity(self):
        self.workingCycle(True)
    def update(self, data):
        self.timeNow = time.localtime();
        while data['time'] != self.timeNow:
            self.timeNow = time.strftime(("%H:%M:%S"))
            print(self.timeNow)
            time.sleep(1)
        self.startActivity()
    def workingCycle(self, flag):
        if flag:
            subprocess.run(["libreoffice", "--writer"])
class __main__:
    LinuxAgent(data).update(data);