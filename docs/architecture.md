# System Architecture

1. User enters text or records speech in Streamlit.
2. Optional speech recognition converts audio to text.
3. `command_processor.py` maps text to a normalized command.
4. `robot_controller.py` checks emergency stop, boundaries, and obstacles.
5. Valid movements update the robot position and path.
6. `storage.py` records command results in SQLite.
7. Streamlit displays robot state, map, and recent history.

Safety rules: emergency stop rejects movement; moves outside the grid or into obstacles are rejected; unknown commands do not move the robot.
