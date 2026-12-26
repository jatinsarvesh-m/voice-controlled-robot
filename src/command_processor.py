ALIASES = {
    "FORWARD": {"forward", "move forward", "go ahead", "move ahead", "go forward"},
    "BACKWARD": {"backward", "move backward", "move back", "go back", "go backward", "reverse"},
    "LEFT": {"left", "turn left", "rotate left"},
    "RIGHT": {"right", "turn right", "rotate right"},
    "STOP": {"stop", "halt", "stop robot", "emergency stop"},
}
def parse_command(text):
    normalized = " ".join((text or "").lower().strip().replace("-", " ").split())
    for command, phrases in ALIASES.items():
        if normalized in phrases:
            return command
    return "UNKNOWN"
