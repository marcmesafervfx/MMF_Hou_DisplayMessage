# 🚀 Cross-DCC Python Qt Message Widgets

This script provides **custom Qt-based message widgets** that can be used in **multiple DCCs** (Houdini, Maya, Nuke, etc.) or even in a standalone Python shell. It offers both **exception** and **informational** message dialogs with customizable icons, details and behavior.



## 📦 What this tool does

* Displays pop-up messages with optional severity icons.
* Supports detailed messages that can be toggled visible or hidden.
* Automatically integrates with the parent window if available (e.g., Houdini main window).
* Works outside Houdini in any Python environment with PySide6.
* Provides helper functions for quick message display.



## ✨ Features

* Custom exception messages with toggleable detailed text
* Informational messages with icon support
* Dynamic layout resizing
* Cross-DCC compatible (works in Houdini, Maya, Nuke, etc.)
* Can be run in standalone Python with PySide6
* Helper functions for quick display



## 💡 Recommended usage

* Replace standard message dialogs for richer UI feedback.
* Display errors, warnings or confirmations in any DCC or Python environment.
* Assign to custom tools or scripts for enhanced UX.



## ⚠️ Notes & Limitations

* Requires **PySide6**.
* Icons must exist in an `icons` folder relative to the script.
* Designed for cross-DCC usage but may need minor adjustments for non-Houdini environments.
* Can be extended with additional icon types, button actions or custom layouts.



## 📝 Example Usage

```python
app = get_qt_app()

show_exception("Quick Title", "Forbidden Message", severity=1)
show_exception("Quick Title", "Warning Message", severity=0)
show_info("The script ran properly.")
```


Happy scripting 🚀
