class Player:
    def __init__(self, name="", role_type="Balanced Manager"):
        self.name = name
        self.role_type = role_type
        self.teamwork = 50
        self.fan_support = 50
        self.stress = 20
        self.performance = 50
        self.current_scene = "scene_1"

    def apply_role_bonus(self):
        if self.role_type == "Strict Manager":
            self.performance += 8
            self.stress += 5
        elif self.role_type == "Supportive Manager":
            self.teamwork += 8
            self.fan_support += 5
        elif self.role_type == "Balanced Manager":
            self.teamwork += 4
            self.performance += 4

    def apply_effects(self, effects):
        self.teamwork += effects.get("teamwork", 0)
        self.fan_support += effects.get("fan_support", 0)
        self.stress += effects.get("stress", 0)
        self.performance += effects.get("performance", 0)
        self._clamp_stats()

    def _clamp_stats(self):
        self.teamwork = max(0, min(100, self.teamwork))
        self.fan_support = max(0, min(100, self.fan_support))
        self.stress = max(0, min(100, self.stress))
        self.performance = max(0, min(100, self.performance))
