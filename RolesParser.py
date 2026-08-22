import re

roles = []
subroles = []
elseroles = [
    "SOLO PVP",
    "FREE FOR ALL",
    "STOP AND GO",
    "HOT POTATO",
    "Hider",
    "Seeker",
    "Fox",
    "Troll",
    "Jumper",
    "Detector",
    "Jet",
    "Dasher",
    "Locator",
    "Venter",
    "Agent",
    "Taskinator",
    "SPEEDRUN",
    "CAPTURE THE FLAGS",
    "NATURAL DISASTERS",
    "ROOM RUSH",
    "KING OF THE ZONES",
    "QUIZ",
    "THE MIND GAME",
    "BED WARS",
    "DEATHRACE",
    "MINGLE",
    "SNOWDOWN",
]

def load_roles(file_path: str, get_space: bool = False):
    global roles, subroles, elseroles

    roles.clear()
    subroles.clear()

    mode = "roles"

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.split("//")[0].strip()

            if (
                not line
                or line.startswith("namespace")
                or line.startswith("public enum")
                or line in ("{", "}")
            ):
                continue

            match = re.match(r"([A-Za-z_][A-Za-z0-9_]*)", line)
            if not match:
                continue

            name = match.group(1)

            if name == "SpellCaster":
                name = "Spellcaster"

            if name == "GA":
                name = "Guardian Angel"

            if get_space:
                name = re.sub(r'(?<=.)(?=[A-Z])', ' ', name)

            if name == "Challenger":
                mode = "ignore"

            if name == "NotAssigned":
                mode = "subroles"
                continue

            if name.endswith("EHR"):
                continue

            if mode == "roles":
                roles.append(name)
            elif mode == "subroles":
                subroles.append(name)