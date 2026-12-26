from dataclasses import dataclass

@dataclass(frozen=True)
class CommandResult:
    status: str
    message: str

class RobotController:
    def __init__(self, grid_size=10):
        if grid_size < 5:
            raise ValueError("grid_size must be at least 5")
        self.grid_size = grid_size
        self.obstacles = {(2, 2), (2, 3), (5, 4), (6, 4), (7, 7)}
        self.reset()

    def reset(self):
        self.x, self.y, self.direction = 0, 0, "NORTH"
        self.path = [(0, 0)]
        self.commands_executed = 0
        self.emergency_stopped = False

    def emergency_stop(self):
        self.emergency_stopped = True

    def clear_emergency_stop(self):
        self.emergency_stopped = False

    def execute(self, command):
        command = (command or "UNKNOWN").upper()
        if self.emergency_stopped and command != "STOP":
            return CommandResult("REJECTED", "Emergency stop is active. Clear it before moving.")
        if command == "STOP":
            self.commands_executed += 1
            return CommandResult("SUCCESS", "Stop command acknowledged.")
        if command == "UNKNOWN":
            return CommandResult("REJECTED", "Command not recognized.")
        headings = ["NORTH", "EAST", "SOUTH", "WEST"]
        if command in ("LEFT", "RIGHT"):
            i = headings.index(self.direction)
            self.direction = headings[(i + (1 if command == "RIGHT" else -1)) % 4]
            self.commands_executed += 1
            return CommandResult("SUCCESS", f"Turned {command.lower()}; facing {self.direction.lower()}.")
        if command not in ("FORWARD", "BACKWARD"):
            return CommandResult("REJECTED", "Unsupported command.")
        dx, dy = {"NORTH": (0, 1), "EAST": (1, 0), "SOUTH": (0, -1), "WEST": (-1, 0)}[self.direction]
        sign = 1 if command == "FORWARD" else -1
        nx, ny = self.x + dx * sign, self.y + dy * sign
        if not (0 <= nx < self.grid_size and 0 <= ny < self.grid_size):
            return CommandResult("REJECTED", "Movement blocked: grid boundary reached.")
        if (nx, ny) in self.obstacles:
            return CommandResult("REJECTED", "Movement blocked: obstacle detected.")
        self.x, self.y = nx, ny
        self.path.append((nx, ny))
        self.commands_executed += 1
        return CommandResult("SUCCESS", f"Moved {command.lower()} to ({nx}, {ny}).")
