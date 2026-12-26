from src.command_processor import parse_command
def test_forward_aliases():
    assert parse_command("Go ahead") == "FORWARD"
    assert parse_command("move forward") == "FORWARD"
def test_backward_alias():
    assert parse_command("move back") == "BACKWARD"
def test_turn_aliases():
    assert parse_command("turn left") == "LEFT"
    assert parse_command("right") == "RIGHT"
def test_unknown():
    assert parse_command("dance around") == "UNKNOWN"
