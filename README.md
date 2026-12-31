# Word AutoTyper

A small desktop application that types text into whichever window you have focused — including Microsoft Word. You paste or load text, set a typing speed and an initial delay, then press Start. The app simulates real keystrokes with [PyAutoGUI](https://pyautogui.readthedocs.io/), so the text is entered as if you were typing it yourself.

This project is a modification of the original [AutoTyper](https://github.com/Parveshdhull/AutoTyper) project by Parveshdhull. See [Attribution](#original-project-attribution).

## Overview

Typing long passages by hand is slow and tiring. Word AutoTyper lets you prepare the text in advance and have it typed into the active window at a comfortable pace. It was built for situations where the text must be entered as keyboard input rather than pasted (for example, a forms-based system or a document where pasting is not permitted or not practical).

The application is a single Tkinter window: a text box for your prepared text, controls for speed and delay, and a progress bar with an estimated time remaining.

## Objectives

- Provide a simple, beginner-friendly way to automate typing into any active window.
- Keep the interface to one screen with no configuration files.
- Make the typing feel natural by supporting adjustable speed, sentence pauses and paragraph pauses.
- Offer a safe way to stop immediately (Pause and Stop buttons, plus PyAutoGUI's fail-safe).
- Remain small and dependency-light.

## Features

- Paste prepared English text directly into the text box.
- Load text from a `.txt` file.
- Adjustable typing speed in words per minute (WPM). Default: **40 WPM**.
- Adjustable initial delay before typing begins (default: **5 seconds**), giving you time to switch to Word.
- Pause and resume at any time.
- Stop typing at any time.
- Optional pause between sentences (after `.`, `!` and `?`).
- Optional pause between paragraphs (after each newline).
- Progress bar and estimated remaining time while typing.
- Types into whichever application is focused, including Microsoft Word.
- `pyautogui.FAILSAFE = True`: moving the mouse pointer to the top-left corner of the screen aborts the run.

## Technologies Used

- **Python 3** — the application language.
- **Tkinter** — the graphical user interface (included with Python; no separate install needed).
- **PyAutoGUI** — simulates keyboard input in the active window.
- **threading** — runs the typing loop in a background thread so the window stays responsive.

## Project Structure

```
AutoTyper/
├── wordTyperGUI.py        # The Word AutoTyper application (modified)
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── LICENSE                # Apache License 2.0 (from the original project)
├── .gitignore             # Files Git should not track
├── assets/
│   └── screenshots/       # Placeholder for your own screenshots
├── autoTyper.py           # Original AutoTyper command-line script
├── autoTyperGUI.py        # Original AutoTyper GUI
├── Linux Executable/      # Original pre-built Linux executable and screenshot
├── Window Executable/     # Original pre-built Windows executable
└── .github/
    └── FUNDING.yml        # Original project sponsorship link
```

The original AutoTyper files (`autoTyper.py`, `autoTyperGUI.py`, the `* Executable/` folders and `.github/`) are kept as-is from the upstream project. Only `wordTyperGUI.py` is the new application.

## Installation (Windows)

These steps assume you have Python 3 installed. Check with:

```powershell
python --version
```

Open PowerShell in the project folder.

### 1. Create a virtual environment

A virtual environment is a private folder of Python packages for this project, so it does not affect anything else on your computer.

```powershell
py -m venv .venv
```

### 2. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

You should see `(.venv)` appear at the start of your prompt. If PowerShell blocks the script with an execution-policy error, run this once for the current session and try again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## How to Run

With the virtual environment active:

```powershell
python wordTyperGUI.py
```

## Usage

1. Start the application with the command above.
2. Either paste your text into the large text box, or click **Load .txt** and choose a text file.
3. Set the **WPM** value (default `40`). A higher number types faster.
4. Set the **Initial delay (s)** value (default `5`). This is the countdown before typing starts.
5. Leave **Pause between sentences** and **Pause between paragraphs** checked if you want short breaks; uncheck either one for continuous typing.
6. Click **Start**.
7. During the countdown, click into the Word document (or any other window) where the text should be typed, and place the cursor where you want it.
8. Typing begins automatically. Watch the progress bar and the estimated time remaining at the bottom of the window.
9. Use **Pause** / **Resume** to interrupt and continue, or **Stop** to end the run.
10. Use **Clear** to empty the text box.

### Fail-safe

`pyautogui.FAILSAFE = True` is enabled. If anything goes wrong, move your mouse pointer quickly to the top-left corner of the screen to abort the run. You can also press **Stop** in the window, or click **Pause** first if you need a moment.

## Important Limitations

- The text is typed into **whatever window is focused**. If you click elsewhere during typing, the text will be entered into that window instead.
- PyAutoGUI sends keystrokes to the system, not to a specific window. Keep the target window focused for the whole run.
- Typing speed is approximate: the WPM value is converted to a per-character interval using the common 5-characters-per-word estimate, and sentence/paragraph pauses add time on top.
- Special or accented characters may type incorrectly if the target application uses a different keyboard layout or handles input in an unusual way.
- The **initial delay** must be long enough for you to switch windows. Five seconds is a reasonable default; increase it if you need more time.
- The progress bar and estimated remaining time are estimates, not exact measurements.
- The app does not modify or save the target document; it only sends keystrokes.
- This application is intended for legitimate data-entry and accessibility use. Do not use it to misrepresent who typed a document. It has no stealth or evasion features.
- The pre-built executables in `Linux Executable/` and `Window Executable/` belong to the original AutoTyper project and do not contain this application.

## Original Project Attribution

This project is a modification of **AutoTyper** by **Parveshdhull**:

- Repository: https://github.com/Parveshdhull/AutoTyper
- License: Apache License 2.0

The original files `autoTyper.py`, `autoTyperGUI.py`, `LICENSE`, the executable folders and `.github/FUNDING.yml` come from that repository and remain unmodified. The new application is `wordTyperGUI.py`.

In accordance with the Apache License 2.0:

- The original `LICENSE` file is preserved unchanged.
- Modifications and additions are clearly identified in this README.
- The original copyright and attribution notices are retained.

The original project also had a sponsorship page and contact details; those are still present in its own files and are not part of this application.

## License

This project is distributed under the **Apache License, Version 2.0**. See the [LICENSE](LICENSE) file for the full text.

The license applies to the original AutoTyper work and to this modified version. No new or different license terms are introduced.
