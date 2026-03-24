import sqlite3
from datetime import datetime

from player import Player

DB_NAME = "bgyo_rpg.db"


class DatabaseManager:
    def __init__(self, db_name=DB_NAME):
        self.db_name = db_name
        self._create_tables()

    def _connect(self):
        return sqlite3.connect(self.db_name)

    def _create_tables(self):
        conn = self._connect()
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS saves (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                role_type TEXT NOT NULL,
                teamwork INTEGER NOT NULL,
                fan_support INTEGER NOT NULL,
                stress INTEGER NOT NULL,
                performance INTEGER NOT NULL,
                current_scene TEXT NOT NULL,
                saved_at TEXT NOT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS endings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                ending_name TEXT NOT NULL,
                unlocked_at TEXT NOT NULL
            )
            """
        )
        conn.commit()
        conn.close()

    def save_game(self, player):
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("DELETE FROM saves")
        cur.execute(
            """
            INSERT INTO saves (
                player_name, role_type, teamwork, fan_support,
                stress, performance, current_scene, saved_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                player.name,
                player.role_type,
                player.teamwork,
                player.fan_support,
                player.stress,
                player.performance,
                player.current_scene,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )
        conn.commit()
        conn.close()

    def load_game(self):
        conn = self._connect()
        cur = conn.cursor()
        cur.execute(
            """
            SELECT player_name, role_type, teamwork, fan_support,
                   stress, performance, current_scene
            FROM saves
            ORDER BY id DESC LIMIT 1
            """
        )
        row = cur.fetchone()
        conn.close()
        if not row:
            return None

        player = Player(row[0], row[1])
        player.teamwork = row[2]
        player.fan_support = row[3]
        player.stress = row[4]
        player.performance = row[5]
        player.current_scene = row[6]
        return player

    def save_ending(self, player_name, ending_name):
        conn = self._connect()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO endings (player_name, ending_name, unlocked_at) VALUES (?, ?, ?)",
            (
                player_name,
                ending_name,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )
        conn.commit()
        conn.close()

    def get_endings(self):
        conn = self._connect()
        cur = conn.cursor()
        cur.execute(
            "SELECT player_name, ending_name, unlocked_at FROM endings ORDER BY id DESC"
        )
        rows = cur.fetchall()
        conn.close()
        return rows
