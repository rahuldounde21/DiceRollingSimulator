"""
🎲 Dice Rolling Simulator
A modern, dark-themed GUI dice simulator built with Python and Tkinter.

Features:
- Roll 1–6 dice at once
- Smooth rolling animation
- Roll history with timestamps
- Statistics tracking (total rolls, average, most common)
- Keyboard shortcut (Space/Enter to roll)
- Hover effects on buttons
- Clean, beginner-friendly code
"""

import tkinter as tk
from tkinter import font as tkfont
import random
import time
from collections import Counter
from datetime import datetime


# ──────────────────────────────────────────────
#  CONSTANTS & THEME
# ──────────────────────────────────────────────

# Unicode dice faces (⚀ = 1, ⚁ = 2, … ⚅ = 6)
DICE_FACES = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}

# Dark-theme color palette
COLORS = {
    "bg":           "#1a1a2e",   # Deep navy background
    "surface":      "#16213e",   # Slightly lighter surface
    "card":         "#0f3460",   # Card / panel background
    "accent":       "#e94560",   # Red accent (buttons, highlights)
    "accent_hover": "#ff6b6b",   # Lighter red on hover
    "accent2":      "#533483",   # Purple accent
    "text":         "#eaeaea",   # Primary text
    "text_dim":     "#a0a0b0",   # Secondary / dimmed text
    "success":      "#06d6a0",   # Green for positive stats
    "dice_face":    "#ffffff",   # Dice emoji color
    "history_odd":  "#1a1a2e",   # Alternating row colors
    "history_even": "#16213e",
}

# Animation settings
ANIMATION_FRAMES   = 12    # How many random frames to show
ANIMATION_DELAY_MS = 60    # Milliseconds between each frame


# ──────────────────────────────────────────────
#  UTILITY FUNCTIONS
# ──────────────────────────────────────────────

def roll_single_die() -> int:
    """Return a random integer from 1 to 6 (inclusive)."""
    return random.randint(1, 6)


def roll_dice(count: int) -> list[int]:
    """
    Roll `count` dice and return a list of results.

    Args:
        count: Number of dice to roll (1–6).

    Returns:
        List of integers, each between 1 and 6.
    """
    return [roll_single_die() for _ in range(count)]


def dice_to_str(values: list[int]) -> str:
    """Convert a list of dice values to Unicode dice face characters."""
    return "  ".join(DICE_FACES[v] for v in values)


def get_timestamp() -> str:
    """Return current time formatted as HH:MM:SS."""
    return datetime.now().strftime("%H:%M:%S")


# ──────────────────────────────────────────────
#  STATISTICS TRACKER
# ──────────────────────────────────────────────

class StatsTracker:
    """Tracks roll history and computes live statistics."""

    def __init__(self):
        self.all_values: list[int] = []   # Every individual die result ever rolled
        self.roll_count: int = 0          # Number of roll actions (not individual dice)
        self.roll_totals: list[int] = []  # Sum of each roll action

    def record(self, values: list[int]) -> None:
        """Record a new roll result."""
        self.all_values.extend(values)
        self.roll_count += 1
        self.roll_totals.append(sum(values))

    def average(self) -> float:
        """Average total per roll action (returns 0 if no rolls yet)."""
        if not self.roll_totals:
            return 0.0
        return sum(self.roll_totals) / len(self.roll_totals)

    def most_common(self) -> int | str:
        """Most frequently rolled individual die face (returns '—' if no data)."""
        if not self.all_values:
            return "—"
        return Counter(self.all_values).most_common(1)[0][0]

    def reset(self) -> None:
        """Clear all recorded history."""
        self.all_values.clear()
        self.roll_count = 0
        self.roll_totals.clear()


# ──────────────────────────────────────────────
#  MAIN APPLICATION CLASS
# ──────────────────────────────────────────────

class DiceSimulator(tk.Tk):
    """
    Main application window.

    Layout (top → bottom):
    ┌─────────────────────────────┐
    │  Title bar                  │
    ├────────────┬────────────────┤
    │  Left:     │  Right:        │
    │  Dice      │  History       │
    │  Display   │  Panel         │
    │  Controls  │                │
    │  Stats     │                │
    └────────────┴────────────────┘
    """

    def __init__(self):
        super().__init__()

        # ── Window setup ──
        self.title("🎲 Dice Rolling Simulator")
        self.configure(bg=COLORS["bg"])
        self.resizable(True, True)
        self.minsize(780, 560)

        # ── State variables ──
        self.num_dice   = tk.IntVar(value=2)    # How many dice to roll
        self.is_rolling = False                  # Prevent overlapping animations
        self.stats      = StatsTracker()
        self.history    : list[dict] = []        # Roll history records

        # ── Build UI ──
        self._setup_fonts()
        self._build_ui()
        self._bind_shortcuts()

        # Center window on screen
        self._center_window(900, 620)

    # ── Setup helpers ──────────────────────────

    def _setup_fonts(self):
        """Define all font objects used across the app."""
        self.font_title   = tkfont.Font(family="Segoe UI", size=22, weight="bold")
        self.font_subtitle= tkfont.Font(family="Segoe UI", size=10)
        self.font_dice    = tkfont.Font(family="Segoe UI Emoji", size=64)
        self.font_sum     = tkfont.Font(family="Segoe UI", size=32, weight="bold")
        self.font_label   = tkfont.Font(family="Segoe UI", size=11)
        self.font_btn     = tkfont.Font(family="Segoe UI", size=12, weight="bold")
        self.font_small   = tkfont.Font(family="Segoe UI", size=9)
        self.font_stat    = tkfont.Font(family="Segoe UI", size=13, weight="bold")

    def _center_window(self, w: int, h: int):
        """Place the window in the center of the screen."""
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _bind_shortcuts(self):
        """Register keyboard shortcuts."""
        self.bind("<space>",  lambda e: self._start_roll())
        self.bind("<Return>", lambda e: self._start_roll())
        self.bind("<r>",      lambda e: self._start_roll())
        self.bind("<Escape>", lambda e: self._reset())

    # ── UI Construction ────────────────────────

    def _build_ui(self):
        """Assemble all UI sections."""
        self._build_header()

        # Main content area (left panel + right panel)
        content = tk.Frame(self, bg=COLORS["bg"])
        content.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=2)
        content.rowconfigure(0, weight=1)

        self._build_left_panel(content)
        self._build_right_panel(content)

    def _build_header(self):
        """Top title bar."""
        hdr = tk.Frame(self, bg=COLORS["card"], pady=12)
        hdr.pack(fill="x", padx=16, pady=(16, 10))

        tk.Label(hdr, text="🎲 Dice Rolling Simulator",
                 font=self.font_title, bg=COLORS["card"], fg=COLORS["text"]
                 ).pack()
        tk.Label(hdr, text="Press Space, Enter, or R to roll  •  Esc to reset",
                 font=self.font_subtitle, bg=COLORS["card"], fg=COLORS["text_dim"]
                 ).pack()

    def _build_left_panel(self, parent):
        """Left column: dice display, controls, stats."""
        left = tk.Frame(parent, bg=COLORS["bg"])
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        left.rowconfigure(0, weight=1)

        self._build_dice_card(left)
        self._build_controls_card(left)
        self._build_stats_card(left)

    def _build_dice_card(self, parent):
        """Card that shows animated dice faces and the sum."""
        card = self._make_card(parent)
        card.pack(fill="x", pady=(0, 8))

        # Dice faces label (large emoji)
        self.lbl_dice = tk.Label(
            card, text="⚀  ⚀", font=self.font_dice,
            bg=COLORS["card"], fg=COLORS["dice_face"],
            pady=10
        )
        self.lbl_dice.pack()

        # Sum display
        sum_row = tk.Frame(card, bg=COLORS["card"])
        sum_row.pack(pady=(0, 8))

        tk.Label(sum_row, text="Total:", font=self.font_label,
                 bg=COLORS["card"], fg=COLORS["text_dim"]).pack(side="left", padx=(0, 8))

        self.lbl_sum = tk.Label(sum_row, text="—", font=self.font_sum,
                                bg=COLORS["card"], fg=COLORS["accent"])
        self.lbl_sum.pack(side="left")

        # Status message (e.g. "Rolling…")
        self.lbl_status = tk.Label(
            card, text="Click Roll Dice or press Space to start!",
            font=self.font_small, bg=COLORS["card"], fg=COLORS["text_dim"]
        )
        self.lbl_status.pack(pady=(0, 6))

    def _build_controls_card(self, parent):
        """Card with dice count selector and action buttons."""
        card = self._make_card(parent)
        card.pack(fill="x", pady=(0, 8))

        # ── Dice count selector ──
        count_row = tk.Frame(card, bg=COLORS["card"])
        count_row.pack(pady=(4, 10))

        tk.Label(count_row, text="Number of Dice:", font=self.font_label,
                 bg=COLORS["card"], fg=COLORS["text"]).pack(side="left", padx=(0, 12))

        for n in range(1, 7):
            self._make_radio_btn(count_row, n)

        # ── Action buttons ──
        btn_row = tk.Frame(card, bg=COLORS["card"])
        btn_row.pack(pady=(0, 6))

        self.btn_roll = self._make_button(
            btn_row, "🎲  Roll Dice", self._start_roll,
            COLORS["accent"], COLORS["accent_hover"]
        )
        self.btn_roll.pack(side="left", padx=(0, 12))

        self.btn_reset = self._make_button(
            btn_row, "↺  Reset", self._reset,
            COLORS["accent2"], "#7a5fa3"
        )
        self.btn_reset.pack(side="left")

    def _build_stats_card(self, parent):
        """Card displaying running statistics."""
        card = self._make_card(parent)
        card.pack(fill="x")

        tk.Label(card, text="📊 Statistics", font=self.font_label,
                 bg=COLORS["card"], fg=COLORS["text_dim"]).pack(anchor="w", padx=8, pady=(6, 4))

        stat_grid = tk.Frame(card, bg=COLORS["card"])
        stat_grid.pack(fill="x", padx=8, pady=(0, 8))

        # Three stat columns
        self.lbl_stat_rolls = self._make_stat_col(stat_grid, "Total Rolls", "0")
        self.lbl_stat_avg   = self._make_stat_col(stat_grid, "Avg Total",   "—")
        self.lbl_stat_mode  = self._make_stat_col(stat_grid, "Most Common", "—")

    def _build_right_panel(self, parent):
        """Right column: scrollable roll history."""
        right = tk.Frame(parent, bg=COLORS["bg"])
        right.grid(row=0, column=1, sticky="nsew")
        right.rowconfigure(1, weight=1)

        card = self._make_card(right)
        card.pack(fill="both", expand=True)
        card.rowconfigure(1, weight=1)
        card.columnconfigure(0, weight=1)

        # Header row with clear button
        hdr = tk.Frame(card, bg=COLORS["card"])
        hdr.grid(row=0, column=0, sticky="ew", padx=8, pady=(6, 4))

        tk.Label(hdr, text="📜 Roll History", font=self.font_label,
                 bg=COLORS["card"], fg=COLORS["text_dim"]).pack(side="left")

        clear_btn = tk.Button(
            hdr, text="Clear", font=self.font_small,
            bg=COLORS["surface"], fg=COLORS["text_dim"],
            relief="flat", cursor="hand2",
            command=self._clear_history
        )
        clear_btn.pack(side="right")

        # Scrollable list area
        list_frame = tk.Frame(card, bg=COLORS["card"])
        list_frame.grid(row=1, column=0, sticky="nsew", padx=4, pady=(0, 4))
        list_frame.rowconfigure(0, weight=1)
        list_frame.columnconfigure(0, weight=1)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.history_listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            bg=COLORS["surface"], fg=COLORS["text"],
            font=self.font_small, relief="flat",
            selectbackground=COLORS["accent"],
            activestyle="none",
            borderwidth=0, highlightthickness=0,
        )
        self.history_listbox.grid(row=0, column=0, sticky="nsew")
        scrollbar.config(command=self.history_listbox.yview)

    # ── Widget factory helpers ─────────────────

    def _make_card(self, parent) -> tk.Frame:
        """Return a styled card Frame."""
        return tk.Frame(parent, bg=COLORS["card"], padx=14, pady=10,
                        relief="flat", bd=0)

    def _make_button(self, parent, text, command, color, hover_color) -> tk.Button:
        """
        Create a styled button with hover effect.

        The button changes background on mouse-enter/leave.
        """
        btn = tk.Button(
            parent, text=text, command=command,
            font=self.font_btn,
            bg=color, fg="#ffffff",
            activebackground=hover_color, activeforeground="#ffffff",
            relief="flat", cursor="hand2",
            padx=18, pady=8, bd=0,
        )
        # Hover bindings
        btn.bind("<Enter>", lambda e: btn.config(bg=hover_color))
        btn.bind("<Leave>", lambda e: btn.config(bg=color))
        return btn

    def _make_radio_btn(self, parent, value: int) -> tk.Radiobutton:
        """Create a number selector radio button for dice count."""
        rb = tk.Radiobutton(
            parent, text=str(value), variable=self.num_dice, value=value,
            font=self.font_label,
            bg=COLORS["card"], fg=COLORS["text"],
            selectcolor=COLORS["accent"],
            activebackground=COLORS["card"],
            relief="flat", cursor="hand2",
            padx=6,
        )
        rb.pack(side="left")
        return rb

    def _make_stat_col(self, parent, label: str, value: str) -> tk.Label:
        """Create a labeled stat column; returns the value Label for later updates."""
        col = tk.Frame(parent, bg=COLORS["card"])
        col.pack(side="left", expand=True)

        tk.Label(col, text=label, font=self.font_small,
                 bg=COLORS["card"], fg=COLORS["text_dim"]).pack()

        val_lbl = tk.Label(col, text=value, font=self.font_stat,
                           bg=COLORS["card"], fg=COLORS["success"])
        val_lbl.pack()
        return val_lbl

    # ── Roll logic & animation ─────────────────

    def _start_roll(self):
        """
        Entry point for a roll action.
        Guards against overlapping animations, then starts the animation loop.
        """
        if self.is_rolling:
            return  # Ignore if already animating

        self.is_rolling = True
        self.btn_roll.config(state="disabled")
        self.lbl_status.config(text="Rolling…", fg=COLORS["accent"])

        # Determine final values now (animation will show randoms, then reveal these)
        n = self.num_dice.get()
        final_values = roll_dice(n)

        self._animate_roll(frame=0, total_frames=ANIMATION_FRAMES,
                           final_values=final_values)

    def _animate_roll(self, frame: int, total_frames: int, final_values: list[int]):
        """
        Recursive animation: show random dice faces for `total_frames` frames,
        then display the final result.

        Args:
            frame:        Current animation frame index.
            total_frames: How many random frames to show.
            final_values: The real roll result to show at the end.
        """
        if frame < total_frames:
            # Show a random intermediate frame
            n = len(final_values)
            random_values = roll_dice(n)
            self.lbl_dice.config(text=dice_to_str(random_values))
            self.lbl_sum.config(text=str(sum(random_values)), fg=COLORS["text_dim"])

            # Schedule next frame (delay increases toward the end for a "slow down" effect)
            delay = ANIMATION_DELAY_MS + int(frame * 8)
            self.after(delay, lambda: self._animate_roll(frame + 1, total_frames, final_values))
        else:
            # Animation complete → show real result
            self._show_result(final_values)

    def _show_result(self, values: list[int]):
        """
        Display the final roll result and update history + stats.

        Args:
            values: List of dice values from this roll.
        """
        total = sum(values)

        # Update dice display
        self.lbl_dice.config(text=dice_to_str(values))
        self.lbl_sum.config(text=str(total), fg=COLORS["accent"])
        self.lbl_status.config(
            text=f"Rolled {len(values)} {'die' if len(values)==1 else 'dice'}  ·  Total: {total}",
            fg=COLORS["text_dim"]
        )

        # Record in stats tracker
        self.stats.record(values)

        # Add to history list
        self._add_history_entry(values, total)

        # Refresh stats display
        self._update_stats()

        # Re-enable controls
        self.is_rolling = False
        self.btn_roll.config(state="normal")

    # ── History management ─────────────────────

    def _add_history_entry(self, values: list[int], total: int):
        """Prepend a new entry to the roll history listbox."""
        faces = "  ".join(DICE_FACES[v] for v in values)
        entry = f"  {get_timestamp()}   {faces}   →  {total}"

        # Insert at top of list
        self.history_listbox.insert(0, entry)

        # Alternate row colors for readability
        count = self.history_listbox.size()
        color = COLORS["history_odd"] if count % 2 == 0 else COLORS["history_even"]
        self.history_listbox.itemconfig(0, bg=color, fg=COLORS["text"])

        # Keep history manageable (max 200 entries)
        if count > 200:
            self.history_listbox.delete("end")

    def _clear_history(self):
        """Remove all entries from the history listbox (does NOT reset stats)."""
        self.history_listbox.delete(0, "end")

    # ── Stats display ──────────────────────────

    def _update_stats(self):
        """Refresh the three stat labels from the StatsTracker."""
        avg = self.stats.average()
        mode = self.stats.most_common()

        self.lbl_stat_rolls.config(text=str(self.stats.roll_count))
        self.lbl_stat_avg.config(text=f"{avg:.1f}" if avg else "—")
        self.lbl_stat_mode.config(
            text=f"{DICE_FACES.get(mode, '—')} {mode}" if isinstance(mode, int) else "—"
        )

    # ── Reset ──────────────────────────────────

    def _reset(self):
        """Reset everything to initial state."""
        if self.is_rolling:
            return  # Don't reset mid-animation

        # Reset dice display
        self.lbl_dice.config(text="⚀  ⚀")
        self.lbl_sum.config(text="—", fg=COLORS["accent"])
        self.lbl_status.config(
            text="Click Roll Dice or press Space to start!",
            fg=COLORS["text_dim"]
        )

        # Reset stats tracker and labels
        self.stats.reset()
        self.lbl_stat_rolls.config(text="0")
        self.lbl_stat_avg.config(text="—")
        self.lbl_stat_mode.config(text="—")

        # Clear history
        self._clear_history()

        # Reset dice count to 2
        self.num_dice.set(2)


# ──────────────────────────────────────────────
#  ENTRY POINT
# ──────────────────────────────────────────────

if __name__ == "__main__":
    app = DiceSimulator()
    app.mainloop()
