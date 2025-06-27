import os
import time
import random
import csv
from pywinauto.application import Application
from pywinauto.keyboard import send_keys

class Excelwin:
    """
    A class to automate data entry in Microsoft Excel.
    """
    def __init__(self, iteration=0):
        """
        Initializes the Excelwin class and starts the automation.
        :param iteration: The iteration number for the filename (e.g., book0, book1, ...)
        """
        self.iteration = iteration
        
        excelwin_dir = os.path.dirname(__file__)
        sample_files = [f for f in os.listdir(excelwin_dir) if f.endswith('.csv')]
        selected_file = random.choice(sample_files)

        self.data_table = []
        with open(os.path.join(excelwin_dir, selected_file), 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                self.data_table.append(row)

        self.type_data_in_excel()

    def type_data_in_excel(self):
        """
        Opens Excel, creates a blank workbook, and types in the data.
        """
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


        # Go to cell A2 to start entering the headers
        # new_doc_window.type_keys('{DOWN}', set_foreground=True)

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
        #send_keys('{TAB}')
        #send_keys('{ENTER}')
        #send_keys('{DOWN}')
        #send_keys('{ENTER}')
        for _ in range(5):
            send_keys('{TAB}')
        send_keys('{ENTER}')

        # Close the current workbook (Ctrl+W)
        new_doc_window.type_keys('^w')
        time.sleep(1)
        
        # Close Excel if it's the last window
        app.kill()

        print("Data entry in the new Excel document is complete.")