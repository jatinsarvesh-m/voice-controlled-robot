import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from src.command_processor import parse_command
from src.robot_controller import RobotController
from src.storage import initialize_db, log_command, get_recent_commands
from src.voice_control import transcribe_audio

st.set_page_config(page_title="Voice-Controlled Robot", page_icon="🤖", layout="wide")
initialize_db()
if "robot" not in st.session_state:
    st.session_state.robot = RobotController()
if "message" not in st.session_state:
    st.session_state.message = "Robot ready."
if "last_command" not in st.session_state:
    st.session_state.last_command = "—"
robot = st.session_state.robot

st.title("Voice-Controlled Robot")
st.caption("Software simulation of voice-command robot navigation and safety control.")
st.warning("Simulation only: no physical robot, motors, or real-world obstacle sensor is controlled.")

with st.sidebar:
    st.header("Simulation controls")
    size = st.slider("Grid size", 5, 20, robot.grid_size)
    if size != robot.grid_size:
        st.session_state.robot = RobotController(size)
        st.rerun()
    if st.button("Reset robot", use_container_width=True):
        robot.reset()
        st.session_state.message = "Robot reset."
        st.rerun()
    if st.button("Emergency stop", type="primary", use_container_width=True):
        robot.emergency_stop()
        st.session_state.message = "Emergency stop activated."
        st.rerun()
    if st.button("Clear emergency stop", use_container_width=True):
        robot.clear_emergency_stop()
        st.session_state.message = "Emergency stop cleared."
        st.rerun()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Position (X, Y)", f"({robot.x}, {robot.y})")
c2.metric("Direction", robot.direction)
c3.metric("Status", "EMERGENCY STOP" if robot.emergency_stopped else "READY")
c4.metric("Commands executed", robot.commands_executed)

def run_command(raw):
    parsed = parse_command(raw)
    result = robot.execute(parsed)
    st.session_state.last_command = raw
    st.session_state.message = result.message
    log_command(raw, parsed, result.status, result.message, robot.x, robot.y)

st.subheader("Command input")
typed = st.text_input("Type a command", placeholder="e.g. move forward, turn left, stop")
if st.button("Execute typed command", type="primary"):
    run_command(typed)
    st.rerun()

st.markdown("**Optional microphone input**")
audio = st.audio_input("Record a voice command")
if audio and st.button("Transcribe and execute"):
    try:
        spoken = transcribe_audio(audio.getvalue())
        run_command(spoken)
        st.rerun()
    except Exception as exc:
        st.error(f"Speech recognition failed: {exc}. Use typed commands instead.")

st.info(f"Latest command: **{st.session_state.last_command}** — {st.session_state.message}")
st.subheader("Robot navigation map")
fig = go.Figure()
ox, oy = zip(*robot.obstacles)
fig.add_trace(go.Scatter(x=list(ox), y=list(oy), mode="markers", marker=dict(symbol="square", size=20, color="#d9534f"), name="Obstacles"))
if len(robot.path) > 1:
    px, py = zip(*robot.path)
    fig.add_trace(go.Scatter(x=list(px), y=list(py), mode="lines", line=dict(color="#2ca8ff", width=3), name="Path"))
fig.add_trace(go.Scatter(x=[robot.x], y=[robot.y], mode="markers+text", text=["ROBOT"], textposition="top center",
                         marker=dict(size=24, color="#2ca8ff", line=dict(width=2, color="white")), name="Robot"))
fig.update_layout(height=500, xaxis=dict(range=[-.5, robot.grid_size-.5], dtick=1, title="X"),
                  yaxis=dict(range=[-.5, robot.grid_size-.5], dtick=1, title="Y", scaleanchor="x"),
                  margin=dict(l=10, r=10, t=20, b=10))
st.plotly_chart(fig, use_container_width=True)
st.subheader("Recent command history")
rows = get_recent_commands(20)
if rows:
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
else:
    st.caption("No commands recorded yet.")
with st.expander("Supported phrases"):
    st.write("Forward: `forward`, `move forward`, `go ahead`")
    st.write("Backward: `backward`, `move back`, `go back`")
    st.write("Turn: `turn left`, `turn right`")
    st.write("Stop: `stop`, `halt`, `stop robot`")
