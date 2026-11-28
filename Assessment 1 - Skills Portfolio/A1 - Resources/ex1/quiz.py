import os
import random
import tkinter as tk
from tkinter import messagebox

# Game settings
WINDOW_W, WINDOW_H = 718, 428
TOTAL_QUESTIONS = 10
QUESTION_TIME = 20
MAX_HEARTS = 3

# Possible locations of the background image
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_CANDIDATES = [
    os.path.join(BASE_DIR, "bg.png"),
    "bg.png",
    os.path.join("assets", "bg.png"),
    os.path.join("public", "assets", "aistudio", "bg.png"),
]


class AlienMathsQuiz:
    # Set up the main game window and variables
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Alien Maths Quiz")
        self.root.geometry(f"{WINDOW_W}x{WINDOW_H}")
        self.root.resizable(False, False)

        # Initialise game values
        self.difficulty = "easy"
        self.score = 0
        self.hearts = MAX_HEARTS
        self.question_num = 0
        self.attempt = 1
        self.time_left = QUESTION_TIME
        self.question_done = False
        self.num1 = 0
        self.num2 = 0
        self.operation = "+"
        self.correct_answer = 0
        self.bg_photo = None
        self.timer_id = None
        self.advance_id = None

        # Create the canvas for the game interface
        self.canvas = tk.Canvas(
            root, width=WINDOW_W, height=WINDOW_H, highlightthickness=0, bg="#0d1330"
        )
        self.canvas.pack(fill="both", expand=True)
        self._load_background()

        self.answer_var = tk.StringVar()
        self.displayStartScreen()

    # Load the background image if it exists
    def _load_background(self) -> None:
        img_path = next((p for p in IMAGE_CANDIDATES if os.path.exists(p)), None)
        if not img_path:
            return
        try:
            self.bg_photo = tk.PhotoImage(file=img_path)
            self.canvas.create_image(0, 0, anchor="nw", image=self.bg_photo, tags="bg")
        except tk.TclError:
            self.bg_photo = None

    # Stop any active timers
    def _cancel_timers(self) -> None:
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        if self.advance_id is not None:
            self.root.after_cancel(self.advance_id)
            self.advance_id = None

    # Clear the screen before displaying new content
    def _clear_ui(self) -> None:
        self._cancel_timers()
        for item in self.canvas.find_all():
            if "bg" not in self.canvas.gettags(item):
                self.canvas.delete(item)

    # Display the remaining hearts
    def _hearts_text(self) -> str:
        filled = "♥ " * self.hearts
        empty = "♡ " * (MAX_HEARTS - self.hearts)
        return f"{(filled + empty).strip()} ({self.hearts}/{MAX_HEARTS})"

    # Display the welcome screen
    def displayStartScreen(self) -> None:
        self._clear_ui()
        self.canvas.create_polygon(
            WINDOW_W - 115, 0, WINDOW_W - 60, 0, WINDOW_W, 60, WINDOW_W, 115,
            fill="#dc2626", outline="#b91c1c", width=2
        )
        self.canvas.create_text(
            WINDOW_W - 42, 42, text="Play now!", angle=-45,
            fill="white", font=("Comic Sans MS", 11, "bold")
        )

        cx = 475
        self.canvas.create_text(
            cx + 2, 82, text="ALIEN", fill="#1e1b4b", font=("Comic Sans MS", 36, "bold")
        )
        self.canvas.create_text(
            cx, 80, text="ALIEN", fill="#fde047", font=("Comic Sans MS", 36, "bold")
        )

        banner = tk.Label(
            self.root, text="MATHS QUIZ", font=("Comic Sans MS", 17, "bold"),
            bg="#f43f5e", fg="white", padx=22, pady=4, relief="ridge", bd=3
        )
        self.canvas.create_window(cx, 134, window=banner)

        # Play button opens the difficulty menu
        play_btn = tk.Button(
            self.root, text="▶  PLAY", font=("Comic Sans MS", 17, "bold"),
            bg="#2563eb", fg="white", activebackground="#1d4ed8",
            activeforeground="white", padx=24, pady=10, bd=4, relief="raised",
            cursor="hand2", command=self.displayMenu
        )
        self.canvas.create_window(cx, 230, window=play_btn)

        prompt_lbl = tk.Label(
            self.root, text="Press play to start the quiz!",
            font=("Comic Sans MS", 12, "bold"), bg="#0f172a", fg="white", padx=12, pady=4
        )
        self.canvas.create_window(cx, 298, window=prompt_lbl)

    # Display the difficulty selection menu
    def displayMenu(self) -> None:
        self._clear_ui()
        panel = tk.Frame(self.root, bg="#0f172a", bd=3, relief="ridge", padx=22, pady=18)
        self.canvas.create_window(475, 218, window=panel)

        tk.Label(
            panel, text="ALIEN MATHS QUIZ", font=("Comic Sans MS", 16, "bold"),
            bg="#0f172a", fg="#fde047"
        ).pack(pady=(0, 2))

        tk.Label(
            panel, text="DIFFICULTY LEVEL", font=("Arial", 12, "bold"),
            bg="#0f172a", fg="white"
        ).pack(pady=(2, 8))

        # Each button starts the quiz at a different difficulty
        options = [
            ("1. Easy (Single-digit)", "easy", "#16a34a"),
            ("2. Moderate (Double-digit)", "moderate", "#d97706"),
            ("3. Advanced (4-digit)", "advanced", "#dc2626"),
        ]
        for label, level, color in options:
            tk.Button(
                panel, text=label, font=("Arial", 11, "bold"), bg=color, fg="white",
                width=24, pady=6, cursor="hand2",
                command=lambda lvl=level: self._start_quiz(lvl)
            ).pack(pady=5)

        tk.Button(
            panel, text="Back", font=("Arial", 10), bg="#334155", fg="white",
            width=10, pady=3, cursor="hand2", command=self.displayStartScreen
        ).pack(pady=(10, 0))