# 🎲 Dice Rolling Simulator

A **modern, dark-themed GUI dice simulator** built with Python and Tkinter.  
Perfect as a beginner-to-intermediate portfolio project — clean code, zero external dependencies, and a polished UI.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## 📸 Preview

```
┌──────────────────────────────────────────┐
│  🎲 Dice Rolling Simulator               │
│  Press Space, Enter, or R to roll        │
├───────────────────────┬──────────────────┤
│  ⚄  ⚂                │  📜 Roll History  │
│  Total:  8            │  12:34:01  ⚄⚂ →8│
│  Rolling 2 dice…      │  12:33:55  ⚁⚅ →7│
│                       │  12:33:40  ⚀⚄ →5│
│  Dice: 1 2 3 4 5 6    │                  │
│  [ 🎲 Roll Dice ] [↺] │                  │
├───────────────────────┤                  │
│  📊 Statistics        │                  │
│  Rolls: 3   Avg: 6.7  │                  │
│  Most Common: ⚄ 5     │                  │
└───────────────────────┴──────────────────┘
```

---

## ✨ Features

| Feature | Details |
|---|---|
| **1–6 dice** | Select any number of dice to roll at once |
| **Smooth animation** | Random faces flash before revealing the result |
| **Roll history** | Timestamped log of every roll (last 200 kept) |
| **Live statistics** | Total rolls · Average total · Most common face |
| **Keyboard shortcuts** | `Space` / `Enter` / `R` = Roll · `Esc` = Reset |
| **Hover effects** | Buttons visually respond to mouse hover |
| **Dark theme** | Deep navy palette with red & purple accents |
| **No dependencies** | 100% standard library — just Python |

---

## 🚀 How to Run

### Prerequisites

- **Python 3.10 or newer** — [Download here](https://www.python.org/downloads/)
- Tkinter is included with standard Python on Windows and macOS.  
  On **Linux** you may need to install it:

```bash
# Ubuntu / Debian
sudo apt install python3-tk

# Fedora
sudo dnf install python3-tkinter

# Arch
sudo pacman -S tk
```

### Installation & Launch

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/dice-simulator.git
cd dice-simulator

# 2. (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies (there are none — but kept for convention)
pip install -r requirements.txt

# 4. Run the app
python main.py
```

---

## 🕹️ Controls

| Action | Keyboard | Mouse |
|---|---|---|
| Roll dice | `Space`, `Enter`, or `R` | Click **🎲 Roll Dice** |
| Reset everything | `Esc` | Click **↺ Reset** |
| Clear history only | — | Click **Clear** in history panel |
| Change dice count | — | Click radio button (1–6) |

---

## 📁 Project Structure

```
dice_simulator/
│── main.py          # All application code (well-commented)
│── assets/
│   └── sounds/      # Placeholder for future sound files
│── README.md        # This file
│── requirements.txt # Dependency list (empty for now)
```

---

## 🧠 Code Architecture

```
main.py
 ├── Constants & Theme         # COLORS dict, DICE_FACES, animation settings
 ├── Utility Functions         # roll_dice(), dice_to_str(), get_timestamp()
 ├── StatsTracker (class)      # Records history, computes avg / most-common
 └── DiceSimulator (class)     # Tkinter root window — all UI & logic
      ├── _setup_fonts()        # Font definitions
      ├── _build_ui()           # Assembles header + left/right panels
      ├── _build_*_card()       # Individual UI sections
      ├── _start_roll()         # Roll entry point (guards against re-entry)
      ├── _animate_roll()       # Recursive animation loop
      ├── _show_result()        # Displays result, updates history & stats
      └── _reset()              # Restores initial state
```

Key design decisions:

- **Single file** — easier for beginners to read top-to-bottom.
- **StatsTracker** is a plain class (no Tkinter), making it independently testable.
- **Animation uses `self.after()`** — non-blocking, so the UI stays responsive.
- **`_make_button()` / `_make_card()`** are factory helpers that eliminate duplicated widget config code.

---

## 🔮 Suggestions for Future Improvements

### Beginner-friendly
- [ ] Add a sound effect (use `winsound` on Windows or `playsound` library)
- [ ] Save roll history to a `.txt` or `.csv` file
- [ ] Add a "Roll again" confirmation dialog

### Intermediate
- [ ] Display a **bar chart** of face frequencies using `matplotlib` or a Canvas widget
- [ ] Support **custom dice** (D4, D8, D10, D12, D20) via a dropdown
- [ ] Allow users to **name sessions** and compare statistics between them
- [ ] Add a **probability calculator** panel ("odds of rolling ≥ 10 with 2d6")

### Advanced
- [ ] Rewrite the UI in **CustomTkinter** for a more modern look
- [ ] Package as a standalone `.exe` / `.app` with PyInstaller
- [ ] Port to a web app using **Streamlit** or **Flask + HTMX**
- [ ] Add multiplayer via **sockets** (each player rolls in turn)

---

## 📄 License

MIT — free to use, modify, and distribute.  
A mention or star ⭐ is always appreciated!
