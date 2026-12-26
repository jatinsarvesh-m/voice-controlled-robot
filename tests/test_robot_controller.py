from src.robot_controller import RobotController
def test_forward():
    r = RobotController()
    assert r.execute("FORWARD").status == "SUCCESS"
    assert (r.x, r.y) == (0, 1)
def test_turn_then_move():
    r = RobotController()
    r.execute("RIGHT"); r.execute("FORWARD")
    assert (r.x, r.y) == (1, 0)
def test_obstacle_blocked():
    r = RobotController()
    r.execute("RIGHT"); r.execute("RIGHT")
    assert r.execute("FORWARD").status == "REJECTED"
    assert (r.x, r.y) == (0, 0)
def test_boundary_blocked():
    r = RobotController(grid_size=5)
    for _ in range(5): r.execute("BACKWARD")
    assert (r.x, r.y) == (0, 0)
def test_emergency_stop():
    r = RobotController(); r.emergency_stop()
    assert r.execute("FORWARD").status == "REJECTED"
    r.clear_emergency_stop()
    assert r.execute("FORWARD").status == "SUCCESS"
