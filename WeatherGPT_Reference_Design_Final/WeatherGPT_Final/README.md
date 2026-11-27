# WeatherGPT — Final Hackathon Package

A premium dark Streamlit weather dashboard with live Open-Meteo weather, 7-day forecast, previous 7 completed days of historical observations, rule-based agent routing, safety knowledge retrieval, multilingual UI/responses, voice input, browser speech output, animated weather scenes, charts and threshold-based alerts.

## Quick start (Windows)
1. Extract the ZIP to a normal folder (do not run from inside the ZIP preview).
2. Install Python 3.10+ and make sure the Python launcher (`py`) or `python` is on PATH.
3. Double-click `run_weathergpt.bat`.
4. The first launch creates `.venv`, installs dependencies, and starts Streamlit. Open the URL shown in the terminal (normally http://localhost:8501).

## Manual start (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Features
- Search a city and fetch current conditions from Open-Meteo.
- Seven-day daily forecast and next-24-hour temperature/rain-probability charts.
- Previous seven completed days from Open-Meteo Archive API, with temperature chart and table.
- Actual chat/voice query routing to current, forecast, historical, or safety paths; latest decision and last 20 session traces are displayed.
- Local safety knowledge passages in English, Hindi and Punjabi for heat, heavy rain/flooding, thunderstorm/lightning, and strong wind.
- Threshold-based advisory alerts for heat, cold, heavy rain, wind/gusts and thunderstorms.
- Animated weather scene changes with the current WMO weather code (sunny, cloudy, rain, snow, thunderstorm).
- Voice recording/transcription (microphone permission and internet required) and browser text-to-speech for the latest answer/current conditions.

## Data, privacy and limitations
- No API key is required. Weather and geocoding are fetched from Open-Meteo over the internet.
- Speech-to-text uses the Google Web Speech recognition endpoint through `SpeechRecognition`; it requires internet and may not recognize every accent/language equally. Browser speech output depends on voices installed in the browser/device.
- Agent routing is transparent rule-based intent detection plus local safety-passage matching and deterministic response templates. It is not a general-purpose LLM, LangGraph agent, or production RAG system.
- Weather thresholds are advisory application rules, not official IMD alerts or emergency warnings. Always follow local authorities for emergencies.
- Chat and agent history are kept in the current Streamlit session only; they are not persisted to a database.
- Weather features require an active internet connection. If APIs are temporarily unavailable, use Refresh and try again later.

## Troubleshooting
- If Windows blocks the batch file, right-click it and choose Run, or use the manual PowerShell commands above.
- If microphone input does not work, allow microphone permission in the browser and check Windows microphone privacy settings.
- If the app says a module is missing, run `python -m pip install -r requirements.txt` inside the activated `.venv`.
- To stop the app, focus the terminal and press `Ctrl+C`.
