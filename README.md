# Voice-Controlled Robot

A Python and Streamlit software simulation that interprets typed or spoken commands and controls a virtual robot moving on a 2D grid.

**Simulation notice:** This project does not control a physical robot, motors, or real obstacle sensors. Optional speech-to-text uses Google's online recognition service; typed commands work without it.

## Dashboard Screenshots

### Main dashboard
![Voice-Controlled Robot dashboard](screenshots/dashboard.png)

### Forward movement
![Robot forward movement](screenshots/forward-movement.png)

### Turning
![Robot turning](screenshots/turning.png)

### Voice command input
![Voice command input](screenshots/voice-command.png)

### Emergency stop
![Emergency stop](screenshots/emergency-stop.png)

## Features
- Natural-language mapping for forward, backward, left, right, and stop.
- Optional microphone recording and speech-to-text.
- 2D grid simulation with direction and movement path.
- Virtual obstacle and boundary detection.
- Emergency stop and reset controls.
- SQLite command history and Streamlit dashboard.
- Unit tests with pytest.

## Technologies
Python, Streamlit, Plotly, SQLite, SpeechRecognition, Pytest.

## Setup (Windows PowerShell)
```powershell
python -m venv venv
.\\venv\\Scripts\\python.exe -m pip install -r requirements.txt
.\\venv\\Scripts\\python.exe -m pytest -q
.\\venv\\Scripts\\python.exe -m streamlit run app.py
```
Open the local URL printed by Streamlit, normally http://localhost:8501.

## Example commands
| Phrase | Action |
|---|---|
| go ahead | Move one cell forward |
| move back | Move one cell backward |
| turn left | Rotate left |
| turn right | Rotate right |
| stop robot | Acknowledge stop |

The robot starts at `(0, 0)` facing NORTH. Each movement command moves one grid cell.

## Limitations
- Speech transcription requires internet and browser microphone permission.
- Obstacles are predefined virtual coordinates.
- This is a software demonstration, not a hardware implementation.
