from story_data import SCENES, ENDINGS


def get_scene(scene_id):
    return SCENES[scene_id]


def get_ending_text(ending_name):
    return ENDINGS[ending_name]


def determine_ending(player):
    if player.stress >= 80:
        return "Burnout Ending"

    if player.teamwork <= 35:
        return "Fractured Stage"

    if player.teamwork >= 75 and player.performance >= 75 and player.stress <= 65:
        return "Spotlight Victory"

    if player.fan_support >= 70:
        return "Crowd Favorite"

    if player.performance >= 70 and player.teamwork >= 60:
        return "Spotlight Victory"

    return "Crowd Favorite"
