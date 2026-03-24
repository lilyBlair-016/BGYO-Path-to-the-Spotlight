import tkinter as tk
import random
import time


# ---------------------------------------------------------------------------
# Minigame configuration: which minigame triggers after which scene
# ---------------------------------------------------------------------------
MINIGAME_TRIGGERS = {
    "scene_2": "rhythm",
    "scene_4": "memory",
    "scene_6": "quicktype",
}

MINIGAME_INTROS = {
    "rhythm": {
        "title": "Rhythm Practice!",
        "description": (
            "Time to rehearse! Notes will fall down four lanes.\n"
            "Press D, F, J, K to hit them when they reach the\n"
            "gold line at the bottom. Get as many hits as you can!"
        ),
    },
    "memory": {
        "title": "Choreography Memory!",
        "description": (
            "Learn the choreography sequence! Watch the moves\n"
            "light up, then repeat them in the same order.\n"
            "Each round adds one more move. How far can you go?"
        ),
    },
    "quicktype": {
        "title": "Fan Reply Challenge!",
        "description": (
            "Fans are sending messages! Type each reply as fast\n"
            "and accurately as you can before time runs out.\n"
            "Speed and accuracy both matter!"
        ),
    },
}


def calculate_rewards(game_type, score, max_score):
    """Return stat effects dict based on minigame performance."""
    ratio = score / max_score if max_score > 0 else 0

    if game_type == "rhythm":
        if ratio >= 0.8:
            return {"performance": 8, "stress": -3}, "Perfect rhythm! The team nails the choreography."
        elif ratio >= 0.5:
            return {"performance": 4, "stress": 1}, "Decent practice. There's room to improve."
        else:
            return {"performance": -2, "stress": 5}, "Rough rehearsal. The team feels the pressure."

    elif game_type == "memory":
        if ratio >= 0.8:
            return {"teamwork": 8, "performance": 5}, "Flawless sync! The group moves as one."
        elif ratio >= 0.5:
            return {"teamwork": 4, "performance": 2}, "Good effort. The choreography is coming together."
        else:
            return {"teamwork": -3, "performance": -2}, "Out of sync. The team struggles to coordinate."

    elif game_type == "quicktype":
        if ratio >= 0.8:
            return {"fan_support": 8, "stress": -3}, "The fans love the replies! Support is soaring."
        elif ratio >= 0.5:
            return {"fan_support": 4, "stress": 1}, "Some good replies. Fans appreciate the effort."
        else:
            return {"fan_support": -2, "stress": 5}, "Slow responses. Some fans feel ignored."

    return {}, ""


# ===========================================================================
#  RHYTHM GAME
# ===========================================================================
class RhythmGame:
    """Notes fall down 4 lanes; player presses D/F/J/K to hit them."""

    LANE_KEYS = ["d", "f", "j", "k"]
    LANE_COLORS = ["#e74c3c", "#2ecc71", "#3498db", "#f1c40f"]
    NOTE_SPEED = 4          # pixels per tick
    TICK_MS = 30            # ms between ticks
    SPAWN_INTERVAL = 600    # ms between note spawns
    GAME_DURATION = 15000   # ms total game time
    HIT_ZONE_Y = 420        # y position of the hit line
    HIT_TOLERANCE = 35      # px tolerance for a hit

    def __init__(self, parent_frame, on_finish):
        self.parent = parent_frame
        self.on_finish = on_finish
        self.score = 0
        self.max_score = 0
        self.notes = []  # list of (canvas_id, lane, y)
        self.running = False

        self.canvas = tk.Canvas(parent_frame, width=500, height=500,
                                bg="#1a1a2e", highlightthickness=0)
        self.canvas.pack(expand=True)

        # lane positions
        self.lane_width = 80
        self.lane_start_x = (500 - self.lane_width * 4) // 2

        # draw lane separators and labels
        for i in range(5):
            x = self.lane_start_x + i * self.lane_width
            self.canvas.create_line(x, 0, x, 500, fill="#333333", width=1)
        for i, key in enumerate(self.LANE_KEYS):
            x = self.lane_start_x + i * self.lane_width + self.lane_width // 2
            self.canvas.create_text(x, 470, text=key.upper(),
                                    font=("Arial", 16, "bold"),
                                    fill="#888888")

        # hit line
        self.canvas.create_line(self.lane_start_x, self.HIT_ZONE_Y,
                                self.lane_start_x + 4 * self.lane_width,
                                self.HIT_ZONE_Y,
                                fill="#f7d64a", width=3)

        # score display
        self.score_text = self.canvas.create_text(
            250, 20, text="Score: 0", font=("Arial", 14, "bold"), fill="white")

        # timer display
        self.timer_text = self.canvas.create_text(
            250, 45, text="", font=("Arial", 11), fill="#aaaaaa")

        # feedback text
        self.feedback_text = self.canvas.create_text(
            250, self.HIT_ZONE_Y - 50, text="",
            font=("Arial", 14, "bold"), fill="#f7d64a")
        self.feedback_after_id = None

        # bind keys
        self.parent.winfo_toplevel().bind("<KeyPress>", self._on_key)

    def start(self):
        self.running = True
        self.start_time = time.time()
        self._spawn_note()
        self._tick()

    def _spawn_note(self):
        if not self.running:
            return
        lane = random.randint(0, 3)
        x = self.lane_start_x + lane * self.lane_width + self.lane_width // 2
        note_id = self.canvas.create_oval(
            x - 18, -18, x + 18, 18,
            fill=self.LANE_COLORS[lane], outline="white", width=2)
        self.notes.append([note_id, lane, 0])
        self.max_score += 1

        elapsed = (time.time() - self.start_time) * 1000
        if elapsed < self.GAME_DURATION:
            self.canvas.after(self.SPAWN_INTERVAL, self._spawn_note)

    def _tick(self):
        if not self.running:
            return

        elapsed = (time.time() - self.start_time) * 1000
        remaining = max(0, (self.GAME_DURATION - elapsed) / 1000)
        self.canvas.itemconfig(self.timer_text, text=f"Time: {remaining:.1f}s")

        # move notes down
        to_remove = []
        for note_data in self.notes:
            note_id, lane, y = note_data
            note_data[2] = y + self.NOTE_SPEED
            self.canvas.move(note_id, 0, self.NOTE_SPEED)
            if note_data[2] > 520:
                to_remove.append(note_data)

        for note_data in to_remove:
            self.canvas.delete(note_data[0])
            self.notes.remove(note_data)

        if elapsed >= self.GAME_DURATION and not self.notes:
            self._end_game()
            return
        elif elapsed >= self.GAME_DURATION + 3000:
            self._end_game()
            return

        self.canvas.after(self.TICK_MS, self._tick)

    def _on_key(self, event):
        if not self.running:
            return
        key = event.keysym.lower()
        if key not in self.LANE_KEYS:
            return

        lane = self.LANE_KEYS.index(key)
        best_note = None
        best_dist = float("inf")

        for note_data in self.notes:
            if note_data[1] == lane:
                dist = abs(note_data[2] - self.HIT_ZONE_Y)
                if dist < best_dist:
                    best_dist = dist
                    best_note = note_data

        if best_note and best_dist <= self.HIT_TOLERANCE:
            self.score += 1
            self.canvas.delete(best_note[0])
            self.notes.remove(best_note)
            self.canvas.itemconfig(self.score_text,
                                   text=f"Score: {self.score}")
            self._show_feedback("HIT!", "#2ecc71")
        elif best_note and best_dist <= self.HIT_TOLERANCE * 2:
            self._show_feedback("Miss!", "#e74c3c")
        else:
            self._show_feedback("Miss!", "#e74c3c")

    def _show_feedback(self, text, color):
        self.canvas.itemconfig(self.feedback_text, text=text, fill=color)
        if self.feedback_after_id:
            self.canvas.after_cancel(self.feedback_after_id)
        self.feedback_after_id = self.canvas.after(
            400, lambda: self.canvas.itemconfig(self.feedback_text, text=""))

    def _end_game(self):
        if not self.running:
            return
        self.running = False
        self.parent.winfo_toplevel().unbind("<KeyPress>")
        self.on_finish(self.score, self.max_score)


# ===========================================================================
#  MEMORY MATCH GAME
# ===========================================================================
class MemoryGame:
    """Watch a sequence of moves and repeat them. Each round adds one."""

    MOVES = ["Up", "Down", "Left", "Right"]
    MOVE_COLORS = {"Up": "#e74c3c", "Down": "#2ecc71",
                   "Left": "#3498db", "Right": "#f1c40f"}
    MAX_ROUNDS = 7

    def __init__(self, parent_frame, on_finish):
        self.parent = parent_frame
        self.on_finish = on_finish
        self.sequence = []
        self.player_input = []
        self.current_round = 0
        self.showing = False
        self.score = 0
        self.max_score = self.MAX_ROUNDS

        self.canvas = tk.Canvas(parent_frame, width=500, height=500,
                                bg="#1a1a2e", highlightthickness=0)
        self.canvas.pack(expand=True)

        # info text
        self.info_text = self.canvas.create_text(
            250, 30, text="Watch the sequence...",
            font=("Arial", 14, "bold"), fill="white")

        self.round_text = self.canvas.create_text(
            250, 60, text="Round: 0 / 7",
            font=("Arial", 11), fill="#aaaaaa")

        # create move buttons (arrow-style)
        self.buttons = {}
        positions = {
            "Up": (250, 180),
            "Down": (250, 340),
            "Left": (170, 260),
            "Right": (330, 260),
        }
        self.btn_rects = {}
        self.btn_texts = {}
        for move, (cx, cy) in positions.items():
            size = 55
            rect_id = self.canvas.create_rectangle(
                cx - size, cy - size, cx + size, cy + size,
                fill="#2b2b3d", outline="#555555", width=2)
            text_id = self.canvas.create_text(
                cx, cy, text=move,
                font=("Arial", 15, "bold"), fill="white")
            self.btn_rects[move] = rect_id
            self.btn_texts[move] = text_id
            self.canvas.tag_bind(rect_id, "<Button-1>",
                                 lambda e, m=move: self._on_click(m))
            self.canvas.tag_bind(text_id, "<Button-1>",
                                 lambda e, m=move: self._on_click(m))

        # feedback
        self.feedback_text = self.canvas.create_text(
            250, 440, text="",
            font=("Arial", 14, "bold"), fill="#f7d64a")

    def start(self):
        self._next_round()

    def _next_round(self):
        if self.current_round >= self.MAX_ROUNDS:
            self._end_game()
            return

        self.current_round += 1
        self.canvas.itemconfig(self.round_text,
                               text=f"Round: {self.current_round} / {self.MAX_ROUNDS}")
        self.sequence.append(random.choice(self.MOVES))
        self.player_input = []
        self.showing = True
        self.canvas.itemconfig(self.info_text, text="Watch the sequence...")
        self.canvas.after(600, lambda: self._show_sequence(0))

    def _show_sequence(self, index):
        if index >= len(self.sequence):
            # reset all buttons
            for move in self.MOVES:
                self.canvas.itemconfig(self.btn_rects[move], fill="#2b2b3d")
            self.showing = False
            self.canvas.itemconfig(self.info_text, text="Your turn! Repeat the sequence.")
            return

        # reset previous
        for move in self.MOVES:
            self.canvas.itemconfig(self.btn_rects[move], fill="#2b2b3d")

        # highlight current
        current_move = self.sequence[index]
        self.canvas.itemconfig(self.btn_rects[current_move],
                               fill=self.MOVE_COLORS[current_move])

        self.canvas.after(500, lambda: self._show_sequence(index + 1))

    def _on_click(self, move):
        if self.showing:
            return
        if len(self.player_input) >= len(self.sequence):
            return

        expected = self.sequence[len(self.player_input)]
        self.player_input.append(move)

        if move == expected:
            # flash green briefly
            self.canvas.itemconfig(self.btn_rects[move], fill="#2ecc71")
            self.canvas.after(200, lambda m=move:
                              self.canvas.itemconfig(self.btn_rects[m],
                                                     fill="#2b2b3d"))

            if len(self.player_input) == len(self.sequence):
                self.score += 1
                self.canvas.itemconfig(self.feedback_text,
                                       text=f"Correct! +1",
                                       fill="#2ecc71")
                self.canvas.after(800, self._next_round)
        else:
            # flash red
            self.canvas.itemconfig(self.btn_rects[move], fill="#e74c3c")
            self.canvas.itemconfig(self.feedback_text,
                                   text=f"Wrong! The correct move was {expected}.",
                                   fill="#e74c3c")
            self.canvas.after(1200, self._end_game)

    def _end_game(self):
        self.on_finish(self.score, self.max_score)


# ===========================================================================
#  QUICK-TYPE GAME
# ===========================================================================
class QuickTypeGame:
    """Type fan reply phrases as fast and accurately as possible."""

    PHRASES = [
        "we love you BGYO",
        "keep going aces",
        "proud of the boys",
        "best comeback ever",
        "BGYO fighting",
        "legends on stage",
        "the grind pays off",
        "aces forever",
        "vocals on point",
        "teamwork makes the dream",
        "shine bright BGYO",
        "world class performers",
    ]
    GAME_DURATION = 25000  # ms
    PHRASES_COUNT = 6

    def __init__(self, parent_frame, on_finish):
        self.parent = parent_frame
        self.on_finish = on_finish
        self.score = 0
        self.max_score = self.PHRASES_COUNT
        self.current_index = 0
        self.phrase_list = random.sample(self.PHRASES, self.PHRASES_COUNT)
        self.running = False

        self.frame = tk.Frame(parent_frame, bg="#1a1a2e")
        self.frame.pack(expand=True, fill="both", padx=40, pady=20)

        tk.Label(self.frame, text="Type the fan reply!",
                 font=("Arial", 16, "bold"), fg="white",
                 bg="#1a1a2e").pack(pady=(20, 5))

        self.timer_label = tk.Label(self.frame, text="Time: 25.0s",
                                    font=("Arial", 11), fg="#aaaaaa",
                                    bg="#1a1a2e")
        self.timer_label.pack(pady=(0, 5))

        self.progress_label = tk.Label(
            self.frame, text=f"Reply 1 / {self.PHRASES_COUNT}",
            font=("Arial", 11), fg="#aaaaaa", bg="#1a1a2e")
        self.progress_label.pack(pady=(0, 15))

        # phrase to type
        self.phrase_display = tk.Label(
            self.frame, text="", font=("Arial", 20, "bold"),
            fg="#f7d64a", bg="#1a1a2e", wraplength=420)
        self.phrase_display.pack(pady=(10, 15))

        # input field
        self.entry = tk.Entry(self.frame, font=("Arial", 16),
                              width=35, justify="center")
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", self._on_submit)

        # submit button
        tk.Button(self.frame, text="Submit", command=self._on_submit,
                  font=("Arial", 12, "bold"), bg="#6b59c9", fg="white",
                  activebackground="#8573dd", relief="flat",
                  padx=20, pady=6, cursor="hand2").pack(pady=8)

        # feedback
        self.feedback_label = tk.Label(self.frame, text="",
                                       font=("Arial", 13, "bold"),
                                       fg="white", bg="#1a1a2e")
        self.feedback_label.pack(pady=5)

        # score
        self.score_label = tk.Label(self.frame,
                                    text="Score: 0",
                                    font=("Arial", 12), fg="white",
                                    bg="#1a1a2e")
        self.score_label.pack(pady=5)

    def start(self):
        self.running = True
        self.start_time = time.time()
        self._show_phrase()
        self._tick_timer()
        self.entry.focus_set()

    def _show_phrase(self):
        if self.current_index >= self.PHRASES_COUNT:
            self._end_game()
            return
        self.phrase_display.config(text=self.phrase_list[self.current_index])
        self.progress_label.config(
            text=f"Reply {self.current_index + 1} / {self.PHRASES_COUNT}")
        self.entry.delete(0, tk.END)

    def _on_submit(self, event=None):
        if not self.running:
            return
        typed = self.entry.get().strip().lower()
        target = self.phrase_list[self.current_index].lower()

        if typed == target:
            self.score += 1
            self.feedback_label.config(text="Perfect!", fg="#2ecc71")
        elif self._similarity(typed, target) >= 0.7:
            self.score += 1
            self.feedback_label.config(text="Close enough!", fg="#f1c40f")
        else:
            self.feedback_label.config(text="Not quite...", fg="#e74c3c")

        self.score_label.config(text=f"Score: {self.score}")
        self.current_index += 1
        self.frame.after(500, self._show_phrase)

    def _similarity(self, a, b):
        """Simple character-level similarity ratio."""
        if not a and not b:
            return 1.0
        if not a or not b:
            return 0.0
        matches = sum(c1 == c2 for c1, c2 in zip(a, b))
        return matches / max(len(a), len(b))

    def _tick_timer(self):
        if not self.running:
            return
        elapsed = (time.time() - self.start_time) * 1000
        remaining = max(0, (self.GAME_DURATION - elapsed) / 1000)
        self.timer_label.config(text=f"Time: {remaining:.1f}s")

        if elapsed >= self.GAME_DURATION:
            self._end_game()
            return

        self.frame.after(100, self._tick_timer)

    def _end_game(self):
        if not self.running:
            return
        self.running = False
        self.on_finish(self.score, self.max_score)
