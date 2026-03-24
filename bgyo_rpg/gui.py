import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

from player import Player
from database import DatabaseManager
from game_logic import get_scene, get_ending_text, determine_ending
from minigames import (MINIGAME_TRIGGERS, MINIGAME_INTROS, calculate_rewards,
                       RhythmGame, MemoryGame, QuickTypeGame)

APP_TITLE = "BGYO: Path to the Spotlight"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESOURCES_DIR = os.path.join(BASE_DIR, "resources")

SCENE_BACKGROUNDS = {
    "scene_1": "Planning Room.png",
    "scene_2": "Rehearsal Stage.png",
    "scene_3": "Dance Rehearsal.png",
    "scene_4": "Media Interview.png",
    "scene_5": "Phone Screen.png",
    "scene_6": "Dressing Room.png",
    "scene_7": "Night Rehearsal.png",
    "scene_8": "Fan Meet.png",
    "scene_9": "Concert Stage.png",
}

SCENE_SPRITE_CONFIG = {
    "scene_1": {"sprite_scale": 1.15, "sprite_x": 0.25, "sprite_y": 0.55, "behind_dialogue": True},
    "scene_2": {"sprite_scale": 0},
    "scene_3": {"sprite_scale": 0.38, "sprite_x": 0.55, "sprite_y": 0.38},
    "scene_4": {"sprite_scale": 0},
    "scene_5": {"sprite_scale": 0},
    "scene_6": {"sprite_scale": 0},
    "scene_7": {"sprite_scale": 0},
    "scene_9": {"sprite_scale": 1.15, "sprite_x": 0.25, "sprite_y": 0.55, "behind_dialogue": True},
}


class GameApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("980x650")
        self.root.configure(bg="#121212")
        self.root.resizable(False, False)

        self.db = DatabaseManager()
        self.player = None
        self._image_refs = []

        self.main_frame = tk.Frame(self.root, bg="#121212")
        self.main_frame.pack(fill="both", expand=True)

        self.show_title_screen()

    def clear_screen(self):
        self._image_refs.clear()
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def load_image(self, path, size):
        if not os.path.exists(path):
            return None
        img = Image.open(path)
        img = img.resize(size, Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        self._image_refs.append(photo)
        return photo

    def load_image_fit(self, path, max_width, max_height):
        if not os.path.exists(path):
            return None
        img = Image.open(path)
        ratio = min(max_width / img.width, max_height / img.height)
        new_size = (int(img.width * ratio), int(img.height * ratio))
        img = img.resize(new_size, Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        self._image_refs.append(photo)
        return photo

    def load_sprite(self, path, max_height):
        if not os.path.exists(path):
            return None
        img = Image.open(path)
        ratio = max_height / img.height
        new_size = (int(img.width * ratio), int(img.height * ratio))
        img = img.resize(new_size, Image.NEAREST)
        photo = ImageTk.PhotoImage(img)
        self._image_refs.append(photo)
        return photo

    def make_title_label(self, text, size=24):
        return tk.Label(
            self.main_frame,
            text=text,
            font=("Arial", size, "bold"),
            fg="#f7d64a",
            bg="#121212",
        )

    def make_button(self, text, command, width=22):
        return tk.Button(
            self.main_frame,
            text=text,
            command=command,
            width=width,
            font=("Arial", 12, "bold"),
            bg="#6b59c9",
            fg="white",
            activebackground="#8573dd",
            activeforeground="white",
            relief="flat",
            pady=10,
            cursor="hand2",
        )

    def show_title_screen(self):
        self.clear_screen()

        self.make_title_label(APP_TITLE, 28).pack(pady=(50, 10))
        tk.Label(
            self.main_frame,
            text="A fictional story-based RPG inspired by the pressure, teamwork, and choices behind a major comeback.",
            font=("Arial", 11),
            fg="#e6e6e6",
            bg="#121212",
            wraplength=750,
            justify="center",
        ).pack(pady=(0, 30))

        self.make_button("Start New Game", self.show_character_creation).pack(pady=8)
        self.make_button("Load Game", self.load_game).pack(pady=8)
        self.make_button("View Endings Unlocked", self.show_endings_screen).pack(pady=8)
        self.make_button("Exit", self.root.destroy).pack(pady=8)


    def show_character_creation(self):
        self.clear_screen()

        self.make_title_label("Create Your Profile", 24).pack(pady=(30, 20))

        form = tk.Frame(self.main_frame, bg="#121212")
        form.pack(pady=10)

        tk.Label(form, text="Your Name:", font=("Arial", 12), fg="white", bg="#121212").grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.name_entry = tk.Entry(form, font=("Arial", 12), width=26)
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(form, text="Manager Style:", font=("Arial", 12), fg="white", bg="#121212").grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.role_var = tk.StringVar(value="Balanced Manager")
        roles = ["Strict Manager", "Supportive Manager", "Balanced Manager"]

        role_frame = tk.Frame(form, bg="#121212")
        role_frame.grid(row=1, column=1, padx=10, pady=10, sticky="w")
        for role in roles:
            tk.Radiobutton(
                role_frame,
                text=role,
                variable=self.role_var,
                value=role,
                font=("Arial", 11),
                fg="white",
                bg="#121212",
                selectcolor="#333333",
                activebackground="#121212",
                activeforeground="white",
            ).pack(anchor="w")

        info = (
            "Strict Manager: boosts performance but raises stress\n"
            "Supportive Manager: boosts teamwork and fan support\n"
            "Balanced Manager: gives a stable start"
        )
        tk.Label(
            self.main_frame,
            text=info,
            font=("Arial", 11),
            fg="#dddddd",
            bg="#121212",
            justify="left",
        ).pack(pady=10)

        self.make_button("Begin Story", self.start_new_game).pack(pady=(20, 8))
        self.make_button("Back to Title", self.show_title_screen).pack(pady=8)

    def start_new_game(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("Missing Name", "Please enter your name before starting.")
            return

        self.player = Player(name, self.role_var.get())
        self.player.apply_role_bonus()
        self.show_story_screen(self.player.current_scene)

    def load_game(self):
        loaded_player = self.db.load_game()
        if not loaded_player:
            messagebox.showinfo("No Save Found", "There is no saved game yet.")
            return

        self.player = loaded_player
        self.show_story_screen(self.player.current_scene)

    def save_game(self):
        if not self.player:
            return
        self.db.save_game(self.player)
        messagebox.showinfo("Game Saved", "Your progress has been saved.")

    def _load_bg_cover(self, path, width, height):
        if not os.path.exists(path):
            return None
        img = Image.open(path)
        ratio = max(width / img.width, height / img.height)
        scaled = img.resize((int(img.width * ratio), int(img.height * ratio)), Image.LANCZOS)
        left = (scaled.width - width) // 2
        top = (scaled.height - height) // 2
        cropped = scaled.crop((left, top, left + width, top + height))
        photo = ImageTk.PhotoImage(cropped)
        self._image_refs.append(photo)
        return photo

    def show_story_screen(self, scene_id):
        self.clear_screen()
        scene = get_scene(scene_id)
        self.player.current_scene = scene_id

        container = tk.Frame(self.main_frame, bg="#121212")
        container.pack(fill="both", expand=True)

        right_panel = tk.Frame(container, bg="#232323", width=250)
        right_panel.pack(side="right", fill="y")
        right_panel.columnconfigure(0, minsize=250)

        canvas = tk.Canvas(container, bg="#1c1c1c", highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=True)

        # We need to wait for the canvas to get its actual size before placing
        # items, so we do all layout inside a <Configure> callback that fires
        # once (we unbind after the first call).
        def _layout(event):
            canvas.unbind("<Configure>")
            cw, ch = event.width, event.height

            # ---- layer 1: background image (covers full canvas) ----
            bg_filename = SCENE_BACKGROUNDS.get(scene_id)
            if bg_filename:
                bg_path = os.path.join(RESOURCES_DIR, "backgrounds", bg_filename)
                bg_photo = self._load_bg_cover(bg_path, cw, ch)
                if bg_photo:
                    canvas.create_image(0, 0, image=bg_photo, anchor="nw")

            # dark overlay so text is readable on top of the background
            canvas.create_rectangle(0, 0, cw, ch, fill="#000000", stipple="gray25", outline="")

            # ---- layer 2: character sprite (per-scene positioning) ----
            cfg = SCENE_SPRITE_CONFIG.get(scene_id, {})
            scale = cfg.get("sprite_scale", 0.55)
            sprite_height = int(ch * scale) if scale else 0
            char_photo = None
            if sprite_height > 0:
                char_path = os.path.join(RESOURCES_DIR, "characters", f"{scene['speaker']}.png")
                char_photo = self.load_sprite(char_path, sprite_height)
            if char_photo:
                sprite_x = int(cw * cfg.get("sprite_x", 0.55))
                sprite_y = int(ch * cfg.get("sprite_y", 0.42))
                canvas.create_image(sprite_x, sprite_y, image=char_photo, anchor="center")

            # ---- layer 3: scene title (top-left) ----
            canvas.create_text(
                20, 15, text=scene["title"],
                font=("Arial", 18, "bold"), fill="#f7d64a", anchor="nw",
            )

            # ---- layer 4: choice buttons (horizontal row, centred) ----
            btn_y = int(ch * 0.68)
            choices = scene["choices"]
            btn_frame = tk.Frame(canvas, bg="")
            for col, choice in enumerate(choices):
                btn_frame.columnconfigure(col, weight=1, uniform="choice")

            btn_width = max(18, cw // 40)
            for col, choice in enumerate(choices):
                tk.Button(
                    btn_frame,
                    text=choice["text"],
                    command=lambda c=choice: self.handle_choice(c),
                    font=("Arial", 10, "bold"),
                    bg="#6b59c9", fg="white",
                    activebackground="#8573dd", activeforeground="white",
                    wraplength=int(cw / len(choices)) - 40,
                    justify="center", relief="flat",
                    width=btn_width, pady=8, cursor="hand2",
                ).grid(row=0, column=col, sticky="nsew", padx=6)

            canvas.create_window(cw // 2, btn_y, window=btn_frame, anchor="center", width=cw - 40)

            # ---- layer 5: dialogue box (fixed at bottom) ----
            box_height = 110
            box_top = ch - box_height
            canvas.create_rectangle(0, box_top, cw, ch, fill="#1a1a2e", outline="")
            canvas.create_rectangle(0, box_top, cw, box_top + 3, fill="#f7d64a", outline="")

            canvas.create_text(
                20, box_top + 14,
                text=scene["speaker"],
                font=("Arial", 13, "bold"), fill="#f7d64a", anchor="nw",
            )
            canvas.create_text(
                20, box_top + 40,
                text=scene["text"],
                font=("Arial", 11), fill="#e8e8e8", anchor="nw",
                width=cw - 40,
            )

            # ---- action buttons inside dialogue box ----
            action_frame = tk.Frame(canvas, bg="#1a1a2e")
            for btn_text, btn_cmd in [("Save", self.save_game), ("Title", self.show_title_screen)]:
                tk.Button(
                    action_frame, text=btn_text, command=btn_cmd,
                    font=("Arial", 9, "bold"),
                    bg="#444444", fg="white", relief="flat",
                    padx=8, pady=3, cursor="hand2",
                ).pack(side="left", padx=(0, 8))
            canvas.create_window(cw - 20, box_top + 14, window=action_frame, anchor="ne")

        canvas.bind("<Configure>", _layout)

        # ---- right panel: stats (unchanged) ----
        self.build_stats_panel(right_panel)

    def build_stats_panel(self, parent):
        tk.Label(
            parent,
            text="Player Status",
            font=("Arial", 18, "bold"),
            fg="#f7d64a",
            bg="#232323",
        ).pack(pady=(15, 10))

        lines = [
            ("Name", self.player.name),
            ("Role", self.player.role_type),
            ("Teamwork", self.player.teamwork),
            ("Fan Support", self.player.fan_support),
            ("Stress", self.player.stress),
            ("Performance", self.player.performance),
        ]

        for label, value in lines:
            block = tk.Frame(parent, bg="#2b2b2b")
            block.pack(fill="x", padx=15, pady=4)
            tk.Label(
                block,
                text=f"{label}:",
                font=("Arial", 11, "bold"),
                fg="#ffffff",
                bg="#2b2b2b",
                anchor="w",
            ).pack(fill="x", padx=10, pady=(5, 1))
            tk.Label(
                block,
                text=str(value),
                font=("Arial", 11),
                fg="#dcdcdc",
                bg="#2b2b2b",
                anchor="w",
            ).pack(fill="x", padx=10, pady=(0, 5))

        guide = (
            "Tip:\n"
            "• High teamwork + performance can unlock the best ending\n"
            "• Too much stress can lead to burnout\n"
            "• Fan support helps public reception"
        )
        tk.Label(
            parent,
            text=guide,
            font=("Arial", 10),
            fg="#d4d4d4",
            bg="#232323",
            justify="left",
            wraplength=210,
        ).pack(padx=15, pady=(10, 15), anchor="w")

    def handle_choice(self, choice):
        self.player.apply_effects(choice["effects"])
        next_scene = choice["next"]

        if next_scene == "ENDING":
            self.show_ending_screen()
        else:
            current = self.player.current_scene
            if current in MINIGAME_TRIGGERS:
                game_type = MINIGAME_TRIGGERS[current]
                self.show_minigame_intro(game_type, next_scene)
            else:
                self.show_story_screen(next_scene)

    # ------------------------------------------------------------------
    #  MINIGAME SCREENS
    # ------------------------------------------------------------------
    def show_minigame_intro(self, game_type, next_scene):
        """Show a brief intro screen before the minigame starts."""
        self.clear_screen()
        info = MINIGAME_INTROS[game_type]

        self.make_title_label(info["title"], 26).pack(pady=(60, 15))

        tk.Label(
            self.main_frame,
            text=info["description"],
            font=("Arial", 13),
            fg="#e6e6e6",
            bg="#121212",
            justify="center",
        ).pack(pady=(0, 30))

        self.make_button(
            "Start!", lambda: self.start_minigame(game_type, next_scene)
        ).pack(pady=8)
        self.make_button(
            "Skip Minigame", lambda: self.show_story_screen(next_scene)
        ).pack(pady=8)

    def start_minigame(self, game_type, next_scene):
        """Launch the actual minigame."""
        self.clear_screen()

        self.make_title_label(MINIGAME_INTROS[game_type]["title"], 20).pack(pady=(10, 5))

        game_frame = tk.Frame(self.main_frame, bg="#1a1a2e")
        game_frame.pack(expand=True, fill="both", padx=20, pady=10)

        def on_finish(score, max_score):
            self.show_minigame_results(game_type, score, max_score, next_scene)

        if game_type == "rhythm":
            game = RhythmGame(game_frame, on_finish)
        elif game_type == "memory":
            game = MemoryGame(game_frame, on_finish)
        elif game_type == "quicktype":
            game = QuickTypeGame(game_frame, on_finish)
        else:
            self.show_story_screen(next_scene)
            return

        game.start()

    def show_minigame_results(self, game_type, score, max_score, next_scene):
        """Show results and apply stat changes."""
        self.clear_screen()
        effects, message = calculate_rewards(game_type, score, max_score)

        self.make_title_label("Results", 24).pack(pady=(50, 10))

        ratio = score / max_score if max_score > 0 else 0
        if ratio >= 0.8:
            grade = "Excellent!"
            grade_color = "#2ecc71"
        elif ratio >= 0.5:
            grade = "Good"
            grade_color = "#f1c40f"
        else:
            grade = "Needs Work"
            grade_color = "#e74c3c"

        tk.Label(
            self.main_frame,
            text=grade,
            font=("Arial", 28, "bold"),
            fg=grade_color,
            bg="#121212",
        ).pack(pady=(5, 5))

        tk.Label(
            self.main_frame,
            text=f"Score: {score} / {max_score}",
            font=("Arial", 16),
            fg="white",
            bg="#121212",
        ).pack(pady=5)

        tk.Label(
            self.main_frame,
            text=message,
            font=("Arial", 13),
            fg="#e6e6e6",
            bg="#121212",
            wraplength=500,
            justify="center",
        ).pack(pady=(5, 15))

        # Show stat changes
        if effects:
            changes_lines = []
            for stat, val in effects.items():
                stat_label = stat.replace("_", " ").title()
                sign = "+" if val > 0 else ""
                changes_lines.append(f"{stat_label}: {sign}{val}")
            changes_text = "\n".join(changes_lines)

            tk.Label(
                self.main_frame,
                text="Stat Changes:",
                font=("Arial", 13, "bold"),
                fg="#f7d64a",
                bg="#121212",
            ).pack(pady=(5, 2))
            tk.Label(
                self.main_frame,
                text=changes_text,
                font=("Arial", 12),
                fg="#dcdcdc",
                bg="#121212",
                justify="center",
            ).pack(pady=(0, 15))

            # Apply the effects
            self.player.apply_effects(effects)

        self.make_button("Continue", lambda: self.show_story_screen(next_scene)).pack(pady=15)

    def show_ending_screen(self):
        self.clear_screen()
        ending_name = determine_ending(self.player)
        ending_text = get_ending_text(ending_name)
        self.db.save_ending(self.player.name, ending_name)

        self.make_title_label("Ending Reached", 26).pack(pady=(20, 5))

        ending_image_map = {
            "Burnout Ending": "Burnout Ending.png",
            "Fractured Stage": "Fractured Stage Ending.png",
            "Spotlight Victory": "Spotlight Victory Ending.png",
            "Crowd Favorite": "Crowd Favorite Ending.png",
        }
        ending_image_path = os.path.join(RESOURCES_DIR, "endings", ending_image_map.get(ending_name, ""))
        ending_photo = self.load_image(ending_image_path, (280, 200))
        if ending_photo:
            tk.Label(self.main_frame, image=ending_photo, bg="#121212").pack(pady=5)

        tk.Label(
            self.main_frame,
            text=ending_name,
            font=("Arial", 22, "bold"),
            fg="#ffffff",
            bg="#121212",
        ).pack(pady=5)

        tk.Label(
            self.main_frame,
            text=ending_text,
            font=("Arial", 13),
            fg="#e8e8e8",
            bg="#121212",
            wraplength=760,
            justify="center",
            padx=20,
            pady=10,
        ).pack(pady=5)

        stats_summary = (
            f"Final Stats\n\n"
            f"Teamwork: {self.player.teamwork}\n"
            f"Fan Support: {self.player.fan_support}\n"
            f"Stress: {self.player.stress}\n"
            f"Performance: {self.player.performance}"
        )
        tk.Label(
            self.main_frame,
            text=stats_summary,
            font=("Arial", 12),
            fg="#f0f0f0",
            bg="#1f1f1f",
            width=28,
            height=8,
            justify="left",
        ).pack(pady=15)

        self.make_button("Play Again", self.show_character_creation).pack(pady=8)
        self.make_button("View Endings Unlocked", self.show_endings_screen).pack(pady=8)
        self.make_button("Return to Title", self.show_title_screen).pack(pady=8)

    def show_endings_screen(self):
        self.clear_screen()
        self.make_title_label("Unlocked Endings", 24).pack(pady=(25, 15))

        rows = self.db.get_endings()

        outer = tk.Frame(self.main_frame, bg="#121212")
        outer.pack(fill="both", expand=True, padx=30, pady=10)

        text_widget = tk.Text(
            outer,
            wrap="word",
            font=("Arial", 11),
            bg="#1f1f1f",
            fg="white",
            relief="flat",
            padx=15,
            pady=15,
        )
        text_widget.pack(fill="both", expand=True)

        if not rows:
            text_widget.insert("end", "No endings unlocked yet. Finish a game first.\n")
        else:
            text_widget.insert("end", "Unlocked ending history:\n\n")
            for player_name, ending_name, unlocked_at in rows:
                text_widget.insert(
                    "end",
                    f"Player: {player_name}\nEnding: {ending_name}\nUnlocked At: {unlocked_at}\n\n",
                )

        text_widget.config(state="disabled")

        self.make_button("Back to Title", self.show_title_screen).pack(pady=(10, 20))
