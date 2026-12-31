#!/usr/bin/env python3
"""Simple desktop app to type user-provided text into an existing Word document."""

import os
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

import pyautogui

pyautogui.FAILSAFE = True


class TyperApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Word AutoTyper")
        self.root.geometry("720x560")

        self.pause_event = threading.Event()
        self.stop_event = threading.Event()
        self.worker = None
        self.total_chars = 0
        self.done_chars = 0

        self._build_ui()

    def _build_ui(self):
        frm = tk.Frame(self.root)
        frm.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Controls row
        ctrl = tk.Frame(frm)
        ctrl.pack(fill=tk.X, pady=(0, 8))
         
         
         
         #these are the lines we can customize the wpm and the delay 
        tk.Label(ctrl, text="WPM").pack(side=tk.LEFT)
        self.wpm_var = tk.StringVar(value="40")
        tk.Entry(ctrl, textvariable=self.wpm_var, width=6, justify="center").pack(side=tk.LEFT, padx=(4, 12))

        tk.Label(ctrl, text="Initial delay (s)").pack(side=tk.LEFT)
        self.delay_var = tk.StringVar(value="5")
        tk.Entry(ctrl, textvariable=self.delay_var, width=6, justify="center").pack(side=tk.LEFT, padx=(4, 12))

        self.pause_sentence_var = tk.BooleanVar(value=True)
        tk.Checkbutton(ctrl, text="Pause between sentences", variable=self.pause_sentence_var).pack(side=tk.LEFT, padx=(0, 8))

        self.pause_para_var = tk.BooleanVar(value=True)
        tk.Checkbutton(ctrl, text="Pause between paragraphs", variable=self.pause_para_var).pack(side=tk.LEFT)

        # Buttons
        btns = tk.Frame(frm)
        btns.pack(fill=tk.X, pady=(0, 8))
        self.start_btn = tk.Button(btns, text="Start", command=self.start)
        self.start_btn.pack(side=tk.LEFT, padx=4)
        self.pause_btn = tk.Button(btns, text="Pause", command=self.toggle_pause, state=tk.DISABLED)
        self.pause_btn.pack(side=tk.LEFT, padx=4)
        self.stop_btn = tk.Button(btns, text="Stop", command=self.stop, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Load .txt", command=self.load_file).pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Clear", command=lambda: self.text.delete("1.0", tk.END)).pack(side=tk.LEFT, padx=4)

        # Text area
        self.text = scrolledtext.ScrolledText(frm, undo=True, wrap=tk.WORD)
        self.text.pack(fill=tk.BOTH, expand=True, pady=(0, 8))

        # Progress
        self.progress = ttk.Progressbar(frm, orient="horizontal", mode="determinate")
        self.progress.pack(fill=tk.X)
        self.status_var = tk.StringVar(value="Ready. Place cursor in Word document, then Start.")
        tk.Label(frm, textvariable=self.status_var, anchor="w").pack(fill=tk.X, pady=(4, 0))

    def validate(self):
        try:
            wpm = float(self.wpm_var.get())
            if wpm <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid input", "WPM must be a positive number.")
            return None
        try:
            delay = float(self.delay_var.get())
            if delay < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid input", "Initial delay must be a non-negative number.")
            return None
        data = self.text.get("1.0", tk.END).rstrip("\n")
        if not data.strip():
            messagebox.showerror("Invalid input", "Please paste or load some text.")
            return None
        return wpm, delay, data

    def load_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
        except OSError as e:
            messagebox.showerror("File error", str(e))
            return
        self.text.delete("1.0", tk.END)
        self.text.insert(tk.END, content)

    def start(self):
        if self.worker and self.worker.is_alive():
            return
        result = self.validate()
        if result is None:
            return
        wpm, delay, data = result
        self.stop_event.clear()
        self.pause_event.set()
        self.total_chars = len(data)
        self.done_chars = 0
        self.progress["maximum"] = self.total_chars
        self.progress["value"] = 0
        self.status_var.set("Starting in {:.0f}s...".format(delay))
        self.start_btn.config(state=tk.DISABLED)
        self.pause_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.NORMAL)
        self.worker = threading.Thread(target=self._type, args=(wpm, delay, data), daemon=True)
        self.worker.start()

    def toggle_pause(self):
        if self.pause_event.is_set():
            self.pause_event.clear()
            self.pause_btn.config(text="Resume")
            self.status_var.set("Paused.")
        else:
            self.pause_event.set()
            self.pause_btn.config(text="Pause")
            self.status_var.set("Resumed.")

    def stop(self):
        self.stop_event.set()
        self.pause_event.set()

    def _type(self, wpm, delay, data):
        try:
            time.sleep(delay)
            interval = 60.0 / (wpm * 5.0)
            sentence_pause = 0.3
            para_pause = 0.6

            # Split preserving paragraphs
            paragraphs = data.split("\n")
            for pi, para in enumerate(paragraphs):
                if self.stop_event.is_set():
                    break
                # Type character by character within paragraph
                # Handle sentence pauses
                buffer = ""
                for ch in para:
                    if self.stop_event.is_set():
                        break
                    self.pause_event.wait()
                    pyautogui.write(ch, interval=0)
                    # tiny per-char pacing
                    time.sleep(interval)
                    self.done_chars += 1
                    self._update_progress()
                    # sentence pause
                    if self.pause_sentence_var.get() and ch in ".!?":
                        time.sleep(sentence_pause)
                # newline for paragraph break (except last)
                if pi < len(paragraphs) - 1:
                    if self.stop_event.is_set():
                        break
                    self.pause_event.wait()
                    pyautogui.press("enter")
                    self.done_chars += 1
                    self._update_progress()
                    if self.pause_para_var.get():
                        time.sleep(para_pause)
            self._finish("Done." if not self.stop_event.is_set() else "Stopped.")
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
            self._finish("Error.")

    def _update_progress(self):
        def upd():
            self.progress["value"] = self.done_chars
            remaining = max(self.total_chars - self.done_chars, 0)
            # estimate seconds based on 5 chars/word
            est = remaining / 5.0 * (60.0 / max(float(self.wpm_var.get()), 1))
            self.status_var.set("Typing... {}%  ETA {:.0f}s".format(
                int(self.done_chars / max(self.total_chars, 1) * 100), est))
        self.root.after(0, upd)

    def _finish(self, msg):
        def upd():
            self.status_var.set(msg)
            self.start_btn.config(state=tk.NORMAL)
            self.pause_btn.config(state=tk.DISABLED, text="Pause")
            self.stop_btn.config(state=tk.DISABLED)
        self.root.after(0, upd)


if __name__ == "__main__":
    root = tk.Tk()
    TyperApp(root)
    root.mainloop()
