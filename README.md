# ScreenAI

A macOS desktop assistant written in Python. Press **Command + J** to capture the screen and ask Gemini to analyze it. The response appears in a notification and is copied to the clipboard.

**Privacy** — The screenshot is sent to Google Gemini for processing. Close windows containing private information before using the shortcut. Each answer replaces the current clipboard contents.

## Setup on macOS

From the repository root, create a Python environment and install the dependencies.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m pip install google-generativeai
```

The last command installs the Gemini client imported by `screenai.py`. It is missing from `requirements.txt`.

Set the `GEMINI_API_KEY` environment variable in your terminal session. Keep the key out of source control. The repository also includes a [setup script](setup.sh).

## Using the assistant

1. Start the listener with `python3 screenai.py`.
2. In **System Settings → Privacy & Security**, check that the terminal running the app has Accessibility permission for the shortcut and Screen Recording permission for capture.
3. Display the content you want analyzed and press **Command + J**.
4. Review the result before pasting it with **Command + V**.

## Implementation

[screenai.py](screenai.py) uses `pynput` for keyboard events, `mss` and Pillow for screen capture, and `pyperclip` for the clipboard. The model is configured in the Python source. To change the shortcut, edit the `HOTKEY` set and restart the listener.
