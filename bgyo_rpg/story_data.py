SCENES = {
    "scene_1": {
        "title": "New Beginning",
        "speaker": "Narrator",
        "text": (
            "The comeback project begins. The group has one shot to prove they are ready "
            "for the biggest showcase of their career. As the team's new support manager, "
            "your first move will set the tone for everything that follows."
        ),
        "choices": [
            {
                "text": "Focus on discipline and rehearsal structure.",
                "effects": {"performance": 8, "stress": 5},
                "next": "scene_2",
            },
            {
                "text": "Focus on morale and emotional support.",
                "effects": {"teamwork": 8, "fan_support": 3, "stress": -3},
                "next": "scene_2",
            },
            {
                "text": "Balance rehearsal, rest, and publicity.",
                "effects": {"teamwork": 4, "performance": 4, "fan_support": 4},
                "next": "scene_2",
            },
        ],
    },
    "scene_2": {
        "title": "Rehearsal Conflict",
        "speaker": "Gelo",
        "text": (
            "During practice, Gelo wants a sharper and more demanding choreography. Mikki "
            "argues that the routine should stay natural and expressive. The room gets tense."
        ),
        "choices": [
            {
                "text": "Support Gelo and push for a more difficult routine.",
                "effects": {"performance": 7, "teamwork": -6, "stress": 4},
                "next": "scene_3",
            },
            {
                "text": "Ask them to compromise and combine both ideas.",
                "effects": {"teamwork": 8, "performance": 3, "stress": -1},
                "next": "scene_3",
            },
            {
                "text": "Delay the decision and move to vocal practice instead.",
                "effects": {"stress": -2, "teamwork": -2},
                "next": "scene_3",
            },
        ],
    },
    "scene_3": {
        "title": "Exhaustion Problem",
        "speaker": "Akira",
        "text": (
            "Akira has been staying late to perfect every detail. He insists he can handle it, "
            "but everyone can see he is running on fumes."
        ),
        "choices": [
            {
                "text": "Force a rest day and shorten practice.",
                "effects": {"stress": -8, "teamwork": 5, "performance": -2},
                "next": "scene_4",
            },
            {
                "text": "Push through. The showcase matters too much.",
                "effects": {"performance": 6, "stress": 8, "teamwork": -4},
                "next": "scene_4",
            },
            {
                "text": "Redistribute his parts and let the others help.",
                "effects": {"teamwork": 7, "stress": -5, "performance": 2},
                "next": "scene_4",
            },
        ],
    },
    "scene_4": {
        "title": "Media Interview",
        "speaker": "Interviewer",
        "text": (
            "A live interview suddenly brings up pressure, rivalry, and rumors of tension inside "
            "the team. Cameras are rolling. One wrong move could go viral."
        ),
        "choices": [
            {
                "text": "Answer honestly and highlight the group's real struggles.",
                "effects": {"fan_support": 8, "teamwork": 3, "stress": 2},
                "next": "scene_5",
            },
            {
                "text": "Give a careful PR-safe answer.",
                "effects": {"fan_support": 4, "performance": 2},
                "next": "scene_5",
            },
            {
                "text": "Avoid the question and redirect the conversation.",
                "effects": {"fan_support": -5, "stress": 3},
                "next": "scene_5",
            },
        ],
    },
    "scene_5": {
        "title": "Online Rumor",
        "speaker": "Nate",
        "text": (
            "That night, a rumor spreads online claiming the comeback is falling apart. Fans begin "
            "to worry, and the comments section becomes chaotic."
        ),
        "choices": [
            {
                "text": "Release a calm official statement.",
                "effects": {"fan_support": 6, "stress": -2},
                "next": "scene_6",
            },
            {
                "text": "Ignore it and trust it will pass.",
                "effects": {"fan_support": -7, "stress": 4},
                "next": "scene_6",
            },
            {
                "text": "Post a warm behind-the-scenes update instead.",
                "effects": {"fan_support": 7, "teamwork": 3},
                "next": "scene_6",
            },
        ],
    },
    "scene_6": {
        "title": "Creative Direction",
        "speaker": "JL",
        "text": (
            "The final concept for the showcase is still undecided. The team can go heartfelt, "
            "bold, or experimental. Everyone looks to you for the final call."
        ),
        "choices": [
            {
                "text": "Choose an emotional and sincere concept.",
                "effects": {"fan_support": 6, "teamwork": 4, "performance": 2},
                "next": "scene_7",
            },
            {
                "text": "Choose a bold, high-energy concept.",
                "effects": {"performance": 8, "stress": 4},
                "next": "scene_7",
            },
            {
                "text": "Choose a risky and experimental concept.",
                "effects": {"performance": 5, "fan_support": 3, "stress": 5},
                "next": "scene_7",
            },
        ],
    },
    "scene_7": {
        "title": "Internal Breakdown",
        "speaker": "Mikki",
        "text": (
            "Pressure reaches its peak. A heated argument breaks out over mistakes, expectations, "
            "and trust. This could either break the group or make them stronger."
        ),
        "choices": [
            {
                "text": "Hold a private group talk and let everyone speak honestly.",
                "effects": {"teamwork": 10, "stress": -5, "fan_support": 2},
                "next": "scene_8",
            },
            {
                "text": "Separate everyone for the day and cool things down.",
                "effects": {"stress": -7, "teamwork": -2},
                "next": "scene_8",
            },
            {
                "text": "Force them to keep working and ignore the emotions.",
                "effects": {"performance": 4, "stress": 9, "teamwork": -9},
                "next": "scene_8",
            },
        ],
    },
    "scene_8": {
        "title": "Fan Event Opportunity",
        "speaker": "Event Organizer",
        "text": (
            "A surprise fan event is offered the day before the showcase. It could strengthen public "
            "support, but it would take time away from final practice."
        ),
        "choices": [
            {
                "text": "Attend the full fan event.",
                "effects": {"fan_support": 9, "performance": -3, "stress": 1},
                "next": "scene_9",
            },
            {
                "text": "Skip it and focus fully on rehearsal.",
                "effects": {"performance": 7, "fan_support": -3, "stress": 3},
                "next": "scene_9",
            },
            {
                "text": "Do a short appearance, then return to practice.",
                "effects": {"fan_support": 4, "performance": 4},
                "next": "scene_9",
            },
        ],
    },
    "scene_9": {
        "title": "Final Night",
        "speaker": "Narrator",
        "text": (
            "The showcase is only hours away. The members are nervous, excited, and exhausted. "
            "Your last decision will shape what kind of night this becomes."
        ),
        "choices": [
            {
                "text": "Demand perfection no matter the pressure.",
                "effects": {"performance": 8, "stress": 8, "teamwork": -4},
                "next": "ENDING",
            },
            {
                "text": "Prioritize unity and confidence on stage.",
                "effects": {"teamwork": 8, "stress": -3, "performance": 3},
                "next": "ENDING",
            },
            {
                "text": "Take one bold artistic risk for impact.",
                "effects": {"performance": 5, "fan_support": 5, "stress": 3},
                "next": "ENDING",
            },
        ],
    },
}


ENDINGS = {
    "Spotlight Victory": (
        "The showcase becomes a breakthrough moment. The group performs with power, confidence, "
        "and real unity. Critics praise the stage, and fans celebrate a new era."
    ),
    "Crowd Favorite": (
        "The performance is not flawless, but the sincerity of the team wins everyone over. "
        "The fans leave feeling closer to the group than ever before."
    ),
    "Fractured Stage": (
        "The show continues, but the tension behind the smiles is impossible to ignore. "
        "The stage is finished, yet the future of the team feels uncertain."
    ),
    "Burnout Ending": (
        "They gave everything they had, but the cost was too high. The night ends with concern, "
        "fatigue, and the realization that success without balance can still hurt."
    ),
}
