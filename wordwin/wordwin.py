import os
import random
from pywinauto.application import Application
from pywinauto.keyboard import send_keys
import time

class Wordwin:
    def __init__(self, iteration=1):
        self.iteration = iteration
        sample_files = ["sample1.txt", "sample2.txt", "sample3.txt"]
        wordwin_dir = os.path.dirname(__file__)
        selected_file = random.choice(sample_files)

        with open(os.path.join(wordwin_dir, selected_file), 'r', encoding='utf-8') as f:
            document_text = f.read()

        self.type_text_in_word(document_text)

    def type_text_in_word(self, document_text):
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
        for _ in range(4):
            send_keys('{TAB}')
        send_keys('{ENTER}')
        # Close the entire Word application (Alt+F4)
        send_keys('%{F4}')

        print("Text typed in new Word document.") 