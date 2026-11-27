import html
import json
import requests
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import streamlit.components.v1 as components
from datetime import datetime, date, timedelta

# ============================================================
# WeatherGPT Premium — Streamlit single-file application
# Run: streamlit run app.py
# ============================================================

st.set_page_config(
    page_title="WeatherGPT | Your AI Weather Companion",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- Styling -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root { --bg:#070914; --panel:#10162a; --muted:#9aa6c4; --blue:#55c8ff; --purple:#9b7bff; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp {
 background:
 radial-gradient(ellipse at 12% 5%, rgba(61,103,255,.19), transparent 32%),
 radial-gradient(ellipse at 88% 12%, rgba(143,75,255,.17), transparent 34%),
 linear-gradient(145deg,#070914 0%,#0a1020 48%,#080b17 100%);
 color:#f4f7ff;
}
.block-container { max-width: 1450px; padding-top: 1.1rem; padding-bottom: 3rem; }
header[data-testid="stHeader"] { background:transparent; }
[data-testid="stSidebar"] { background:#0b1020; border-right:1px solid #222b46; }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; letter-spacing:-.035em; color:#f6f8ff; }
p, label, .stMarkdown { color:#dce5ff; }
div[data-testid="stMetric"] {
 background:linear-gradient(145deg,rgba(25,36,66,.9),rgba(13,19,37,.92));
 border:1px solid rgba(116,151,255,.18); padding:18px 20px; border-radius:18px;
 box-shadow:0 12px 35px rgba(0,0,0,.18);
}
div[data-testid="stMetricLabel"] { color:#9eafd6; }
div[data-testid="stMetricValue"] { color:#fff; font-family:'Space Grotesk'; }
.stButton>button {
 border:1px solid rgba(120,163,255,.35); border-radius:12px;
 background:linear-gradient(100deg,#2679ff,#7955f5); color:white;
 font-weight:700; min-height:44px; transition:all .2s ease;
}
.stButton>button:hover { transform:translateY(-2px); box-shadow:0 8px 25px rgba(75,111,255,.35); border-color:#8cbcff; }
.stTextInput input, .stSelectbox div[data-baseweb="select"], .stTextArea textarea {
 background:#111a30 !important; color:#f4f7ff !important; border-color:#2b3a60 !important; border-radius:12px !important;
}
div[data-baseweb="select"] * { color:#f4f7ff !important; }
hr { border-color:rgba(132,157,220,.16); }
.hero {
 position:relative; overflow:hidden; padding:42px 42px 36px; border-radius:28px;
 background:linear-gradient(115deg,rgba(24,47,91,.92),rgba(39,30,86,.82) 58%,rgba(16,24,48,.94));
 border:1px solid rgba(135,170,255,.28);
 box-shadow:0 25px 80px rgba(0,0,0,.26), inset 0 1px rgba(255,255,255,.08);
}
.hero:before { content:""; position:absolute; width:330px;height:330px;right:5%;top:-190px;border-radius:50%;
 background:radial-gradient(circle,rgba(90,198,255,.38),rgba(90,198,255,0) 70%); animation:glow 5s ease-in-out infinite alternate; }
.hero:after { content:""; position:absolute; width:240px;height:240px;right:22%;bottom:-190px;border-radius:50%;
 background:radial-gradient(circle,rgba(165,104,255,.35),rgba(165,104,255,0) 70%); animation:glow 7s ease-in-out infinite alternate-reverse; }
@keyframes glow { from{transform:scale(.85);opacity:.55} to{transform:scale(1.18);opacity:1} }
.hero-content { position:relative;z-index:2; }
.eyebrow { color:#8ddcff; font-size:12px; font-weight:800; letter-spacing:.18em; text-transform:uppercase; }
.hero-title { font-family:'Space Grotesk';font-size:clamp(36px,5vw,62px);font-weight:700;line-height:1.02;letter-spacing:-.055em;margin:12px 0; }
.gradient-text { background:linear-gradient(90deg,#75dcff,#b39aff);-webkit-background-clip:text;background-clip:text;color:transparent; }
.hero-sub { max-width:600px;color:#c1cde9;font-size:16px;line-height:1.7; }
.pill { display:inline-block;padding:7px 12px;border:1px solid rgba(139,185,255,.28);border-radius:30px;background:rgba(10,19,43,.45);color:#c9eaff;font-size:12px;margin:5px 6px 0 0; }
.section-kicker { color:#8ca6d8;text-transform:uppercase;letter-spacing:.15em;font-size:11px;font-weight:800;margin-bottom:6px; }
.section-title { font-family:'Space Grotesk';font-size:27px;font-weight:700;letter-spacing:-.04em;margin:0 0 15px; }
.panel { background:linear-gradient(145deg,rgba(19,29,54,.92),rgba(12,18,35,.96));border:1px solid rgba(127,158,229,.17);border-radius:20px;padding:20px; }
.weather-icon { font-size:54px;filter:drop-shadow(0 8px 18px rgba(95,175,255,.25)); }
.weather-scene { position:relative; height:118px; width:100%; overflow:hidden; border-radius:16px; margin:12px 0 4px; background:linear-gradient(160deg,rgba(50,92,150,.25),rgba(15,25,52,.15)); }
.weather-scene .sun { position:absolute; width:48px;height:48px;border-radius:50%;left:38px;top:24px;background:radial-gradient(circle at 35% 35%,#fff6bf,#ffc45d 65%,#ff9c43);box-shadow:0 0 22px #ffc45d99;animation:sunPulse 3s ease-in-out infinite alternate; }
.weather-scene .cloud { position:absolute;left:112px;top:34px;width:82px;height:28px;border-radius:30px;background:#d8e6ff;box-shadow:inset 0 -5px 9px #8ea7ce;animation:cloudDrift 5s ease-in-out infinite alternate; }
.weather-scene .cloud:before,.weather-scene .cloud:after { content:"";position:absolute;background:inherit;border-radius:50%; }
.weather-scene .cloud:before { width:38px;height:38px;left:13px;top:-19px; }.weather-scene .cloud:after { width:30px;height:30px;right:12px;top:-12px; }
.weather-scene .rain { position:absolute;left:125px;top:72px;width:3px;height:17px;border-radius:4px;background:#71caff;box-shadow:18px 5px #71caff,36px -2px #71caff,54px 4px #71caff;animation:rainFall .75s linear infinite; }
.weather-scene.snow .rain { width:6px;height:6px;border-radius:50%;background:#fff;box-shadow:18px 5px #fff,36px -2px #fff,54px 4px #fff;animation:snowFall 2s linear infinite; }
.weather-scene.storm { background:linear-gradient(160deg,rgba(38,48,82,.65),rgba(10,13,30,.4)); }
.weather-scene.storm .sun { display:none; }.weather-scene.storm .cloud { left:68px;background:#8293b4; }
.weather-scene.storm .bolt { position:absolute;left:150px;top:64px;color:#ffe36e;font-size:30px;animation:flash .9s steps(2,end) infinite; }
.weather-scene.cloudy .sun { opacity:.35; }.weather-scene.cloudy .cloud { left:78px; }
@keyframes sunPulse { to{transform:scale(1.12);box-shadow:0 0 35px #ffc45dcc} }
@keyframes cloudDrift { to{transform:translateX(12px)} }
@keyframes rainFall { to{transform:translateY(19px);opacity:.2} }
@keyframes snowFall { to{transform:translateY(22px) rotate(90deg);opacity:.3} }
@keyframes flash { 0%,80%,100%{opacity:.2} 85%{opacity:1} }
@media (prefers-reduced-motion:reduce) { .weather-scene * { animation:none !important; } }

/* Premium motion layer: ambient particles, floating glass panels and AI orb */
.hero { isolation:isolate; min-height:245px; }
.hero:before { z-index:0; }
.hero:after { z-index:0; }
.hero-content { max-width:720px; }
.hero-orb-wrap { position:absolute; z-index:1; right:7%; top:50%; width:205px; height:205px; transform:translateY(-50%); display:grid; place-items:center; }
.hero-orb { position:relative; width:126px; height:126px; border-radius:50%; background:radial-gradient(circle at 32% 27%,#e4fbff 0%,#72dfff 12%,#387dff 42%,#5940c9 72%,#161a48 100%); box-shadow:0 0 28px #4dbfff99,0 0 70px #6d55ff66,inset -12px -14px 28px #10153e; animation:orbFloat 4.5s ease-in-out infinite; }
.hero-orb:before,.hero-orb:after { content:""; position:absolute; inset:-18px; border:1px solid rgba(116,210,255,.55); border-radius:50%; transform:rotateX(67deg) rotateZ(-20deg); animation:orbRing 8s linear infinite; }
.hero-orb:after { inset:-31px; border-color:rgba(174,137,255,.38); transform:rotateX(72deg) rotateZ(55deg); animation-direction:reverse; animation-duration:11s; }
.orb-core { position:absolute; inset:22px; border-radius:50%; background:radial-gradient(circle at 35% 30%,#ffffffb8,transparent 30%); filter:blur(2px); }
.orb-spark { position:absolute; width:7px;height:7px;border-radius:50%;background:#c8f7ff;box-shadow:0 0 16px #70dcff; }
.orb-spark.one { top:18px;right:18px; }.orb-spark.two { bottom:28px;left:12px;width:5px;height:5px; }
@keyframes orbFloat { 0%,100%{ transform:translateY(0) scale(1) } 50%{ transform:translateY(-10px) scale(1.035) } }
@keyframes orbRing { to{ transform:rotateX(67deg) rotateZ(340deg) } }
@keyframes panelRise { from{opacity:.7;transform:translateY(8px)} to{opacity:1;transform:translateY(0)} }
.panel,.forecast-card,div[data-testid="stMetric"] { transition:transform .28s ease,border-color .28s ease,box-shadow .28s ease; animation:panelRise .55s ease both; }
.panel:hover,.forecast-card:hover,div[data-testid="stMetric"]:hover { transform:translateY(-4px); border-color:rgba(105,205,255,.48); box-shadow:0 16px 38px rgba(30,111,220,.16); }
.forecast-card:hover { background:linear-gradient(150deg,rgba(36,59,105,.98),rgba(19,27,54,.98)); }
.weather-scene { box-shadow:inset 0 0 28px rgba(89,166,255,.12); }
.weather-icon { animation:iconBob 3.5s ease-in-out infinite; }
@keyframes iconBob { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-5px)} }
.ai-orb-label { display:inline-flex;align-items:center;gap:9px;padding:8px 13px;border-radius:30px;background:rgba(28,46,87,.55);border:1px solid rgba(117,184,255,.28);color:#c9eaff;font-size:12px;letter-spacing:.04em; }
.ai-orb-dot { width:8px;height:8px;border-radius:50%;background:#68e6c1;box-shadow:0 0 12px #68e6c1;animation:statusPulse 1.8s ease-in-out infinite; }
@keyframes statusPulse { 50%{opacity:.45;box-shadow:0 0 3px #68e6c1} }
@media(max-width:760px) { .hero { padding:30px 24px; min-height:220px; } .hero-orb-wrap { opacity:.32;right:-24px;transform:translateY(-50%) scale(.78); } .hero-content { position:relative;z-index:2; } }
@media (prefers-reduced-motion:reduce) { .hero-orb,.hero-orb:before,.hero-orb:after,.weather-icon,.ai-orb-dot { animation:none !important; } }

.weather-scene.rain .sun,.weather-scene.snow .sun { display:none; }

.big-temp { font-family:'Space Grotesk';font-size:68px;font-weight:700;line-height:1;letter-spacing:-.07em; }
.muted { color:#9eafd6; }
.alert { padding:13px 16px;border-radius:13px;margin:8px 0;border:1px solid rgba(255,190,100,.24);background:rgba(156,94,24,.12);color:#ffe1b5; }
.good { border-color:rgba(80,220,170,.24);background:rgba(30,140,110,.12);color:#b9f6df; }
.forecast-card { background:linear-gradient(150deg,rgba(25,39,72,.95),rgba(14,20,39,.95));border:1px solid rgba(127,158,229,.17);border-radius:16px;padding:15px 8px;text-align:center; }
.forecast-card .day { color:#a9b9df;font-size:12px; }
.forecast-card .ico { font-size:27px;margin:7px 0; }
.forecast-card .temp { font-size:16px;font-weight:800; }
.footer { text-align:center;color:#7182aa;font-size:12px;padding:25px 0 5px; }
div[data-testid="stTabs"] button { color:#b7c7eb; }
div[data-testid="stTabs"] button[aria-selected="true"] { color:#85d8ff; }

/* ===== WeatherGPT Intelligence Console visual redesign ===== */
:root { --bg:#030817; --panel:#0a1427; --muted:#91a9c9; --blue:#35d5ff; --purple:#7868ff; }
.stApp {
 background:
 radial-gradient(ellipse at 78% -8%,rgba(0,210,255,.20),transparent 34%),
 radial-gradient(ellipse at 15% 22%,rgba(30,93,220,.18),transparent 38%),
 linear-gradient(135deg,#020713 0%,#06152a 48%,#020816 100%) !important;
}
.block-container { max-width:1600px !important; padding-top:1rem !important; }
[data-testid="stSidebar"] {
 background:linear-gradient(180deg,#071326 0%,#050b19 100%) !important;
 border-right:1px solid rgba(71,191,255,.22) !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {color:#a9c4e8}
[data-testid="stSidebar"] hr {border-color:rgba(100,180,255,.16)}
[data-testid="stSidebar"] .stButton>button {
 background:rgba(20,53,86,.5); border:1px solid rgba(80,180,255,.18);
 text-align:left; justify-content:flex-start; color:#d9efff;
}
.hero {
 min-height:300px !important; padding:42px 44px !important;
 border-radius:24px !important;
 background:
 radial-gradient(circle at 78% 42%,rgba(0,224,255,.22),transparent 24%),
 linear-gradient(110deg,rgba(4,17,39,.98),rgba(8,37,67,.92) 55%,rgba(10,15,43,.96)) !important;
 border:1px solid rgba(83,199,255,.32) !important;
 box-shadow:0 25px 85px rgba(0,0,0,.42),inset 0 1px rgba(255,255,255,.07) !important;
}
.hero-title {font-size:clamp(38px,5vw, sixty) !important; font-size:clamp(38px,5vw,60px) !important;}
.hero-sub {max-width:560px !important;font-size:15px !important;color:#bdd2ed !important}
.hero-orb-wrap {right:9% !important;width:250px !important;height:250px !important}
.hero-orb {width:150px !important;height:150px !important}
.panel, .forecast-card, div[data-testid="stMetric"] {
 background:linear-gradient(145deg,rgba(9,26,49,.96),rgba(5,13,29,.97)) !important;
 border:1px solid rgba(72,178,239,.24) !important;
 box-shadow:0 12px 34px rgba(0,0,0,.24),inset 0 1px rgba(255,255,255,.035) !important;
}
div[data-testid="stMetric"] {border-radius:17px !important}
div[data-testid="stMetricValue"] {color:#eafaff !important}
.section-kicker {color:#48d7ef !important;letter-spacing:.18em !important}
.section-title {color:#f1f8ff !important}
.stButton>button {background:linear-gradient(100deg,#087db9,#405ce4) !important;border:1px solid rgba(93,214,255,.4) !important}
.stTextInput input {background:#08182c !important;border:1px solid rgba(73,171,226,.35) !important}
.forecast-card {min-height:150px;backdrop-filter:blur(12px)}
.weather-scene {height:135px !important;background:radial-gradient(circle at 50% 20%,rgba(42,168,255,.2),transparent 65%),linear-gradient(145deg,#102b4b,#071326) !important}
div[data-testid="stPlotlyChart"] {background:rgba(5,15,31,.5);border:1px solid rgba(74,174,235,.16);border-radius:16px;padding:8px}
.footer {border-top:1px solid rgba(90,170,230,.15);margin-top:30px}
@media(max-width:760px){.hero{padding:28px 22px !important}.hero-orb-wrap{right:-55px !important;opacity:.35}}

</style>
""", unsafe_allow_html=True)

# ----------------------------- Helpers -----------------------------
LANG = {
    "English": {
        "search": "Search location", "ask": "Ask WeatherGPT", "send": "Send",
        "current": "Current conditions", "forecast": "7-day forecast",
        "history": "Recent weather", "alerts": "Weather intelligence",
        "feels": "Feels like", "humidity": "Humidity", "wind": "Wind",
        "rain": "Precipitation", "sunrise": "Sunrise", "sunset": "Sunset",
        "voice": "Speak to WeatherGPT", "placeholder": "Ask about weather, forecast or safety...",
    },
    "Hindi": {
        "search": "स्थान खोजें", "ask": "WeatherGPT से पूछें", "send": "भेजें",
        "current": "मौजूदा मौसम", "forecast": "7-दिन का पूर्वानुमान",
        "history": "हाल का मौसम", "alerts": "मौसम अलर्ट",
        "feels": "महसूस", "humidity": "नमी", "wind": "हवा", "rain": "वर्षा",
        "sunrise": "सूर्योदय", "sunset": "सूर्यास्त",
        "voice": "WeatherGPT से बोलें", "placeholder": "मौसम या पूर्वानुमान के बारे में पूछें...",
    },
    "Punjabi": {
        "search": "ਜਗ੍ਹਾ ਲੱਭੋ", "ask": "WeatherGPT ਨੂੰ ਪੁੱਛੋ", "send": "ਭੇਜੋ",
        "current": "ਮੌਜੂਦਾ ਮੌਸਮ", "forecast": "7 ਦਿਨਾਂ ਦੀ ਭਵਿੱਖਬਾਣੀ",
        "history": "ਹਾਲੀਆ ਮੌਸਮ", "alerts": "ਮੌਸਮ ਚੇਤਾਵਨੀਆਂ",
        "feels": "ਮਹਿਸੂਸ", "humidity": "ਨਮੀ", "wind": "ਹਵਾ", "rain": "ਮੀਂਹ",
        "sunrise": "ਸੂਰਜ ਚੜ੍ਹਨਾ", "sunset": "ਸੂਰਜ ਡੁੱਬਣਾ",
        "voice": "WeatherGPT ਨਾਲ ਗੱਲ ਕਰੋ", "placeholder": "ਮੌਸਮ ਬਾਰੇ ਆਪਣਾ ਸਵਾਲ ਲਿਖੋ...",
    }
}

def weather_desc(code):
    mapping = {
        0:("Clear sky","☀️"),1:("Mainly clear","🌤️"),2:("Partly cloudy","⛅"),3:("Overcast","☁️"),
        45:("Fog","🌫️"),48:("Depositing rime fog","🌫️"),51:("Light drizzle","🌦️"),
        53:("Drizzle","🌦️"),55:("Dense drizzle","🌧️"),56:("Freezing drizzle","🌧️"),
        57:("Heavy freezing drizzle","🌧️"),61:("Light rain","🌦️"),63:("Rain","🌧️"),
        65:("Heavy rain","🌧️"),66:("Freezing rain","🌧️"),67:("Heavy freezing rain","🌧️"),
        71:("Light snow","🌨️"),73:("Snow","🌨️"),75:("Heavy snow","❄️"),77:("Snow grains","❄️"),
        80:("Rain showers","🌦️"),81:("Showers","🌧️"),82:("Violent rain showers","⛈️"),
        85:("Snow showers","🌨️"),86:("Heavy snow showers","❄️"),95:("Thunderstorm","⛈️"),
        96:("Thunderstorm with hail","⛈️"),99:("Severe thunderstorm with hail","⛈️")
    }
    return mapping.get(int(code),("Variable conditions","🌡️"))

@st.cache_data(ttl=900, show_spinner=False)
def geocode(place):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    r = requests.get(url, params={"name":place,"count":1,"language":"en","format":"json"}, timeout=15)
    r.raise_for_status()
    results = r.json().get("results",[])
    if not results:
        return None
    x = results[0]
    return {"name":x.get("name",place),"admin":x.get("admin1",""),"country":x.get("country",""),
            "lat":x["latitude"],"lon":x["longitude"],"tz":x.get("timezone","auto")}

@st.cache_data(ttl=600, show_spinner=False)
def get_weather(lat, lon, tz="auto"):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude":lat,"longitude":lon,"timezone":tz,
        "current":"temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m,wind_gusts_10m,wind_direction_10m",
        "hourly":"temperature_2m,precipitation_probability,weather_code,snowfall",
        "daily":"weather_code,temperature_2m_max,temperature_2m_min,sunrise,sunset,precipitation_probability_max,precipitation_sum,wind_speed_10m_max,wind_gusts_10m_max,snowfall_sum",
        "forecast_days":7
    }
    r = requests.get(url,params=params,timeout=20)
    r.raise_for_status()
    return r.json()


@st.cache_data(ttl=3600, show_spinner=False)
def get_historical_weather(lat, lon, tz="auto", days=7):
    """Fetch completed daily observations from Open-Meteo's historical archive."""
    end_day = date.today() - timedelta(days=1)
    start_day = end_day - timedelta(days=days-1)
    params = {
        "latitude": lat, "longitude": lon, "timezone": tz,
        "start_date": start_day.isoformat(), "end_date": end_day.isoformat(),
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,weather_code"
    }
    response = requests.get("https://archive-api.open-meteo.com/v1/archive", params=params, timeout=25)
    response.raise_for_status()
    return response.json()


def route_weather_query(question):
    """Transparent rule-based agent router: selects the data source/tool."""
    q = question.lower()
    if any(k in q for k in ["history", "historical", "past", "yesterday", "last week", "last month",
                            "ਪਿਛਲੇ", "ਬੀਤੇ", "ਇਤਿਹਾਸ", "इतिहास", "पिछले", "बीते", "कल कैसा था", "कल का मौसम था"]):
        return "historical"
    # Hazard-related questions are routed to the safety knowledge tool even
    # when the user does not explicitly say "safety" (e.g. "what about thunderstorm?").
    if any(k in q for k in [
        "safe", "safety", "safely", "what should i do", "precaution", "precautions",
        "emergency", "danger", "alert", "heatwave safety", "thunderstorm safety",
        "thunderstorm", "thunder storms", "thunder", "lightning", "lightning strike",
        "storm", "hail", "heavy rain", "flood", "flooding", "waterlogging",
        "strong wind", "high wind", "windstorm", "cyclone", "heatwave", "heat wave",
        "ਚੇਤਾਵਨੀ", "ਸੁਰੱਖਿਆ", "ਬਚਾਅ", "ਕੀ ਕਰਨਾ ਚਾਹੀਦਾ", "ਤੂਫ਼ਾਨ", "ਗਰਜ", "ਬਿਜਲੀ",
        "ਹੜ੍ਹ", "ਭਾਰੀ ਮੀਂਹ", "ਤੇਜ਼ ਹਵਾ", "ਸੁਰੱਖਿਅਤ", "लाइटनिंग", "आंधी", "तूफान",
        "बिजली", "ओलावृष्टि", "भारी बारिश", "बाढ़", "तेज हवा", "लू", "सुरक्षा",
        "चेतावनी", "बचाव", "क्या करना चाहिए"
    ]):
        return "safety"
    # General precipitation / snowfall questions should use forecast data.
    # Severe-weather phrases above still take priority and go to safety.
    if any(k in q for k in [
        "tomorrow", "kal", "mausam kaisa rahega", "barish", "baarish", "forecast", "next", "week", "rain chance", "will it rain",
        "rain", "rainfall", "snow", "snowfall", "snowing", "precipitation",
        "rain and snowfall", "will there be snow", "chance of snow",
        "कल होगा", "कल कैसा रहेगा", "बारिश", "वर्षा", "बर्फ", "बर्फबारी",
        "अगले", "पूर्वानुमान", "मौसम का अनुमान",
        "ਅਗਲੇ", "ਭਲਕੇ", "ਕੱਲ੍ਹ", "ਮੀਂਹ", "ਬਰਫ਼", "ਬਰਫਬਾਰੀ", "ਮੀਂਹ ਪਵੇਗਾ"
    ]):
        return "forecast"
    return "current"


SAFETY_KNOWLEDGE = [
    {"topic":"heat", "keys":["heat","hot","heatwave","temperature","ਗਰਮੀ","ਲੂ","गर्मी","लू"],
     "en":"Heat safety: drink water regularly, reduce strenuous outdoor activity during the hottest hours, wear light clothing, and move to a cool place if dizzy or weak. Seek urgent medical help for confusion or collapse.",
     "hi":"गर्मी से बचाव: नियमित पानी पिएँ, दोपहर में भारी मेहनत से बचें, हल्के कपड़े पहनें और चक्कर या कमजोरी होने पर ठंडी जगह जाएँ। बेहोशी या भ्रम होने पर तुरंत चिकित्सा सहायता लें।",
     "pa":"ਗਰਮੀ ਤੋਂ ਬਚਾਅ: ਪਾਣੀ ਪੀਂਦੇ ਰਹੋ, ਦੁਪਹਿਰ ਵੇਲੇ ਭਾਰੀ ਕੰਮ ਤੋਂ ਬਚੋ, ਹਲਕੇ ਕੱਪੜੇ ਪਾਓ ਅਤੇ ਚੱਕਰ ਆਉਣ 'ਤੇ ਠੰਢੀ ਥਾਂ ਜਾਓ। ਬੇਹੋਸ਼ੀ ਜਾਂ ਉਲਝਣ ਹੋਵੇ ਤਾਂ ਤੁਰੰਤ ਡਾਕਟਰੀ ਮਦਦ ਲਵੋ।"},
    {"topic":"rain", "keys":["rain","flood","waterlogging","umbrella","ਮੀਂਹ","ਹੜ੍ਹ","बारिश","बाढ़"],
     "en":"Heavy-rain safety: avoid flooded roads and underpasses, never walk or drive through moving floodwater, keep devices dry, and follow local official warnings.",
     "hi":"भारी बारिश से बचाव: जलभराव वाली सड़कों और अंडरपास से बचें। बहते बाढ़ के पानी में पैदल या वाहन से न जाएँ और स्थानीय आधिकारिक चेतावनियों का पालन करें।",
     "pa":"ਭਾਰੀ ਮੀਂਹ ਤੋਂ ਬਚਾਅ: ਪਾਣੀ ਨਾਲ ਭਰੀਆਂ ਸੜਕਾਂ ਅਤੇ ਅੰਡਰਪਾਸ ਤੋਂ ਬਚੋ। ਵਗਦੇ ਹੜ੍ਹ ਦੇ ਪਾਣੀ ਵਿੱਚ ਪੈਦਲ ਜਾਂ ਵਾਹਨ ਨਾਲ ਨਾ ਜਾਓ ਅਤੇ ਸਰਕਾਰੀ ਚੇਤਾਵਨੀਆਂ ਮੰਨੋ।"},
    {"topic":"thunderstorm", "keys":["thunder","lightning","storm","ਤੂਫ਼ਾਨ","ਬਿਜਲੀ","आंधी","बिजली"],
     "en":"Thunderstorm safety: go indoors or into a hard-topped vehicle, stay away from windows, open fields, isolated trees and water. Wait at least 30 minutes after the last thunder before going outside.",
     "hi":"आंधी-तूफान से बचाव: पक्की इमारत या बंद वाहन में जाएँ। खिड़कियों, खुले मैदान, अकेले पेड़ों और पानी से दूर रहें। आखिरी गर्जना के कम से कम 30 मिनट बाद ही बाहर जाएँ।",
     "pa":"ਤੂਫ਼ਾਨ ਤੋਂ ਬਚਾਅ: ਪੱਕੀ ਇਮਾਰਤ ਜਾਂ ਬੰਦ ਗੱਡੀ ਅੰਦਰ ਜਾਓ। ਖਿੜਕੀਆਂ, ਖੁੱਲ੍ਹੇ ਮੈਦਾਨ, ਇਕੱਲੇ ਦਰੱਖਤਾਂ ਅਤੇ ਪਾਣੀ ਤੋਂ ਦੂਰ ਰਹੋ। ਆਖਰੀ ਗਰਜ ਤੋਂ ਘੱਟੋ-ਘੱਟ 30 ਮਿੰਟ ਬਾਅਦ ਹੀ ਬਾਹਰ ਜਾਓ।"},
    {"topic":"wind", "keys":["wind","gust","strong wind","ਹਵਾ","ਤੇਜ਼ ਹਵਾ","हवा","तेज हवा"],
     "en":"Strong-wind safety: stay clear of trees, power lines, scaffolding and loose outdoor objects. Avoid exposed routes on two-wheelers during strong gusts.",
     "hi":"तेज़ हवा से बचाव: पेड़ों, बिजली की तारों, मचान और ढीली बाहरी वस्तुओं से दूर रहें। तेज़ झोंकों में दोपहिया वाहन से खुले रास्तों पर जाने से बचें।",
     "pa":"ਤੇਜ਼ ਹਵਾ ਤੋਂ ਬਚਾਅ: ਦਰੱਖਤਾਂ, ਬਿਜਲੀ ਦੀਆਂ ਤਾਰਾਂ, ਸਕੈਫੋਲਡਿੰਗ ਅਤੇ ਢਿੱਲੀਆਂ ਬਾਹਰੀ ਚੀਜ਼ਾਂ ਤੋਂ ਦੂਰ ਰਹੋ। ਤੇਜ਼ ਝੱਖੜਾਂ ਦੌਰਾਨ ਦੋਪਹੀਆ ਵਾਹਨ 'ਤੇ ਖੁੱਲ੍ਹੇ ਰਸਤੇ ਤੋਂ ਬਚੋ।"},
]


def retrieve_safety_knowledge(question, language):
    """Small local RAG-style retrieval: retrieve the closest relevant safety passage."""
    q = question.lower()
    for item in SAFETY_KNOWLEDGE:
        if any(key in q for key in item["keys"]):
            lang_key = {"English":"en", "Hindi":"hi", "Punjabi":"pa"}.get(language, "en")
            return item[lang_key]
    return None


def localized_weather_response(kind, values, language):
    """Produce real data-backed answers in the selected language."""
    t, feels, humidity, wind, desc, place, rain_chance = values
    if language == "Punjabi":
        if kind == "current":
            return f"{place} ਵਿੱਚ ਇਸ ਵੇਲੇ ਤਾਪਮਾਨ {t:.1f}°C ਹੈ ਅਤੇ ਮਹਿਸੂਸ {feels:.1f}°C ਹੁੰਦਾ ਹੈ। ਮੌਸਮ: {desc}। ਨਮੀ {humidity}% ਅਤੇ ਹਵਾ ਦੀ ਗਤੀ {wind:.0f} km/h ਹੈ।"
        if kind == "forecast":
            return f"{place} ਲਈ ਅਗਲੇ ਦਿਨਾਂ ਵਿੱਚ ਮੀਂਹ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਸੰਭਾਵਨਾ {rain_chance}% ਹੈ। 7 ਦਿਨਾਂ ਦੀ ਭਵਿੱਖਬਾਣੀ ਹੇਠਾਂ ਦਿੱਤੀ ਗਈ ਹੈ।"
        if kind == "safety":
            return f"{place} ਲਈ ਮੌਸਮ ਸੁਰੱਖਿਆ ਅਪਡੇਟ: ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਚੇਤਾਵਨੀਆਂ ਵੇਖੋ ਅਤੇ ਸਥਾਨਕ ਸਰਕਾਰੀ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ।"
        return f"{place} ਦਾ ਪਿਛਲੇ 7 ਦਿਨਾਂ ਦਾ ਅਸਲ ਮੌਸਮੀ ਰਿਕਾਰਡ ਹੇਠਾਂ History ਭਾਗ ਵਿੱਚ ਹੈ।"
    if language == "Hindi":
        if kind == "current":
            return f"{place} में अभी तापमान {t:.1f}°C है और महसूस {feels:.1f}°C होता है। मौसम: {desc}। नमी {humidity}% और हवा की गति {wind:.0f} km/h है।"
        if kind == "forecast":
            return f"{place} में आने वाले दिनों में बारिश की अधिकतम संभावना {rain_chance}% है। 7-दिन का पूर्वानुमान नीचे दिया गया है।"
        if kind == "safety":
            return f"{place} के लिए मौसम सुरक्षा अपडेट: नीचे दिए गए अलर्ट देखें और स्थानीय आधिकारिक निर्देशों का पालन करें।"
        return f"{place} के पिछले 7 दिनों का वास्तविक मौसम रिकॉर्ड नीचे History अनुभाग में है।"
    if kind == "current":
        return f"In {place}, it is {t:.1f}°C and feels like {feels:.1f}°C. Conditions: {desc}. Humidity is {humidity}%, and wind is {wind:.0f} km/h."
    if kind == "forecast":
        return f"For {place}, the maximum rain probability over the next two days is {rain_chance}%. The full 7-day forecast is displayed above."
    if kind == "safety":
        return f"Weather safety update for {place}: review the live alerts below and follow local official advisories."
    return f"The real observed weather record for the previous 7 completed days in {place} is displayed in the Historical Weather section."


def make_alerts(cur, daily):
    """Advisory threshold alerts from the live forecast dataset (not official warnings)."""
    alerts=[]
    temp=float(cur.get("temperature_2m",0) or 0)
    wind=float(cur.get("wind_speed_10m",0) or 0)
    gust=float(cur.get("wind_gusts_10m",0) or 0)
    rain=float(cur.get("precipitation",0) or 0)
    code=int(cur.get("weather_code",0) or 0)
    daily_rain=daily.get("precipitation_sum",[]) or [0]
    daily_wind=daily.get("wind_speed_10m_max",[]) or [0]
    daily_gust=daily.get("wind_gusts_10m_max",[]) or [0]
    max_rain=max([float(x or 0) for x in daily_rain[:2]] or [0])
    max_wind=max([wind]+[float(x or 0) for x in daily_wind[:2]])
    max_gust=max([gust]+[float(x or 0) for x in daily_gust[:2]])
    if temp >= 40:
        alerts.append(("danger","🔥 Extreme heat","Temperature is at or above 40°C. Stay hydrated and avoid prolonged outdoor activity."))
    if temp <= 5:
        alerts.append(("warning","🥶 Cold conditions","Temperature is at or below 5°C. Wear warm layers and take extra care outdoors."))
    if max_gust >= 70 or max_wind >= 50:
        alerts.append(("danger","💨 Strong wind alert","Strong winds or gusts are forecast. Secure loose objects and avoid exposed routes on two-wheelers."))
    elif max_wind >= 35:
        alerts.append(("warning","🌬️ Breezy conditions","Wind may affect outdoor activities and two-wheelers. Check conditions before travelling."))
    if rain >= 7 or max_rain >= 50:
        alerts.append(("danger","🌧️ Heavy rain risk","Heavy precipitation is observed or forecast. Avoid flooded roads and underpasses."))
    elif daily.get("precipitation_probability_max") and max(daily["precipitation_probability_max"][:2]) >= 75:
        alerts.append(("warning","☔ Rain likely soon","High rain probability in the next couple of days. Consider carrying an umbrella."))
    if code in [95,96,99]:
        alerts.append(("danger","⛈️ Thunderstorm detected","Move indoors and stay away from open fields, isolated trees and water."))
    if not alerts:
        alerts.append(("good","✓ No major weather alerts","No configured threshold is currently triggered. Keep checking for updates."))
    return alerts

def _answer_weather_impl(question, place, current, daily, hourly, language, history=None):
    """Agentic-style routing over live weather tools plus retrieved safety knowledge."""
    tool = route_weather_query(question)
    t=current.get("temperature_2m",0)
    feels=current.get("apparent_temperature",t)
    humidity=current.get("relative_humidity_2m",0)
    wind=current.get("wind_speed_10m",0)
    desc,_=weather_desc(current.get("weather_code",0))
    rain_chance=max(daily.get("precipitation_probability_max",[0,0])[:2] or [0])
    values=(t,feels,humidity,wind,desc,place,rain_chance)

    # Retrieve relevant safety knowledge when the question concerns hazards.
    safety_text = retrieve_safety_knowledge(question, language) if tool == "safety" else None
    if safety_text:
        return safety_text

    if tool == "historical":
        if history and history.get("daily",{}).get("time"):
            h=history["daily"]
            avg=sum(h["temperature_2m_max"])/len(h["temperature_2m_max"])
            total_rain=sum(h.get("precipitation_sum",[]))
            if language=="Punjabi":
                return f"{place} ਵਿੱਚ ਪਿਛਲੇ 7 ਪੂਰੇ ਦਿਨਾਂ ਦਾ ਔਸਤ ਵੱਧ ਤੋਂ ਵੱਧ ਤਾਪਮਾਨ {avg:.1f}°C ਅਤੇ ਕੁੱਲ ਮੀਂਹ {total_rain:.1f} mm ਰਿਹਾ। ਹੇਠਾਂ ਇਤਿਹਾਸਕ ਚਾਰਟ ਵੇਖੋ।"
            if language=="Hindi":
                return f"{place} में पिछले 7 पूरे दिनों का औसत अधिकतम तापमान {avg:.1f}°C और कुल वर्षा {total_rain:.1f} mm रही। नीचे ऐतिहासिक चार्ट देखें।"
            return f"Over the previous 7 completed days in {place}, average daily high temperature was {avg:.1f}°C and total precipitation was {total_rain:.1f} mm. See the historical chart below."
        return localized_weather_response("historical",values,language)

    if tool == "forecast":
        q_lower = question.lower()
        precipitation_terms = [
            "rain", "rainfall", "snow", "snowfall", "snowing", "precipitation",
            "बारिश", "वर्षा", "बर्फ", "बर्फबारी", "ਮੀਂਹ", "ਬਰਫ਼", "ਬਰਫਬਾਰੀ"
        ]
        if any(term in q_lower for term in precipitation_terms):
            rain_values = daily.get("precipitation_probability_max", [])[:7]
            snow_values = daily.get("snowfall_sum", [])[:7]
            max_rain = max(rain_values) if rain_values else 0
            total_snow = sum(snow_values) if snow_values else 0
            if language == "Punjabi":
                return (f"{place} ਲਈ ਅਗਲੇ 7 ਦਿਨਾਂ ਵਿੱਚ ਮੀਂਹ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਸੰਭਾਵਨਾ {max_rain}% ਹੈ। "
                        f"ਅਨੁਮਾਨਿਤ ਕੁੱਲ ਬਰਫ਼ਬਾਰੀ {total_snow:.1f} cm ਹੈ। ਇਹ Open-Meteo forecast data 'ਤੇ ਆਧਾਰਿਤ ਹੈ।")
            if language == "Hindi":
                return (f"{place} में अगले 7 दिनों में बारिश की अधिकतम संभावना {max_rain}% है। "
                        f"अनुमानित कुल बर्फबारी {total_snow:.1f} cm है। यह Open-Meteo forecast data पर आधारित है।")
            return (f"For {place}, the maximum daily rain probability over the next 7 days is {max_rain}%. "
                    f"Forecast snowfall total is {total_snow:.1f} cm. This is based on Open-Meteo forecast data.")
        if any(x in question.lower() for x in ["tomorrow","कल","ਭਲਕੇ","ਕੱਲ"]):
            i=1
            d,_=weather_desc(daily["weather_code"][i])
            if language=="Punjabi":
                return f"ਕੱਲ੍ਹ {place} ਵਿੱਚ {d} ਰਹਿਣ ਦੀ ਸੰਭਾਵਨਾ ਹੈ। ਵੱਧ ਤੋਂ ਵੱਧ ਤਾਪਮਾਨ {daily['temperature_2m_max'][i]:.0f}°C, ਘੱਟੋ-ਘੱਟ {daily['temperature_2m_min'][i]:.0f}°C ਅਤੇ ਮੀਂਹ ਦੀ ਸੰਭਾਵਨਾ {daily['precipitation_probability_max'][i]}% ਹੈ।"
            if language=="Hindi":
                return f"कल {place} में {d} रहने की संभावना है। अधिकतम तापमान {daily['temperature_2m_max'][i]:.0f}°C, न्यूनतम {daily['temperature_2m_min'][i]:.0f}°C और बारिश की संभावना {daily['precipitation_probability_max'][i]}% है।"
            return f"Tomorrow in {place}: {d}, high {daily['temperature_2m_max'][i]:.0f}°C, low {daily['temperature_2m_min'][i]:.0f}°C, and {daily['precipitation_probability_max'][i]}% rain probability."
        return localized_weather_response("forecast",values,language)

    if tool == "safety":
        alerts=make_alerts(current,daily)
        summary=" ".join(a[1]+": "+a[2] for a in alerts)
        if language=="Punjabi":
            return "ਮੌਸਮ ਸੁਰੱਖਿਆ ਅਪਡੇਟ: "+summary
        if language=="Hindi":
            return "मौसम सुरक्षा अपडेट: "+summary
        return "Weather safety update: "+summary

    return localized_weather_response("current",values,language)


def answer_weather(question, place, current, daily, hourly, language, history=None):
    """Run the real query path and save an inspectable trace for the UI."""
    intent = route_weather_query(question)
    matched_safety = None
    if intent == "safety":
        q = question.lower()
        for item in SAFETY_KNOWLEDGE:
            if any(key in q for key in item["keys"]):
                matched_safety = item["topic"]
                break

    if intent == "current":
        source = "Open-Meteo Forecast API · current conditions"
        reason = "The query asks about conditions right now; current observations were read from the live weather dataset."
        tool_name = "get_weather() → current"
    elif intent == "forecast":
        source = "Open-Meteo Forecast API · hourly / 7-day forecast"
        reason = "The query contains a future-time or forecast intent; forecast values were read from the fetched forecast dataset."
        tool_name = "get_weather() → hourly + daily"
    elif intent == "historical":
        source = "Open-Meteo Archive API · completed daily observations"
        reason = "The query asks about past weather; the historical archive dataset is used when available."
        tool_name = "get_historical_weather() → daily archive"
    else:
        source = "Local Safety Knowledge Base" if matched_safety else "Live weather alerts / rule engine"
        reason = (f"Safety intent detected and the '{matched_safety}' guidance passage matched the query."
                  if matched_safety else "Safety intent detected; no exact knowledge passage matched, so live alert rules were used.")
        tool_name = "retrieve_safety_knowledge()" if matched_safety else "make_alerts()"

    response = _answer_weather_impl(question, place, current, daily, hourly, language, history)
    trace = {
        "time": datetime.now().strftime("%H:%M:%S"),
        "question": question,
        "intent": intent,
        "tool": tool_name,
        "source": source,
        "reason": reason,
        "retrieved_topic": matched_safety or "No safety passage retrieved",
        "response": response,
    }
    if "agent_logs" not in st.session_state:
        st.session_state.agent_logs = []
    st.session_state.agent_logs.append(trace)
    st.session_state.agent_logs = st.session_state.agent_logs[-20:]
    st.session_state.last_agent_decision = trace
    return response


def weather_scene_html(code):
    """Small CSS weather animation selected from the live WMO weather code."""
    code=int(code or 0)
    if code in (95,96,99):
        kind="storm"
    elif code in (71,73,75,77,85,86):
        kind="snow"
    elif code in (51,53,55,56,57,61,63,65,66,67,80,81,82):
        kind="rain"
    elif code in (2,3,45,48):
        kind="cloudy"
    else:
        kind="sunny"
    bolt='<span class="bolt">ϟ</span>' if kind=="storm" else ''
    cloud='<span class="cloud"></span>' if kind!="sunny" else ''
    rain='<span class="rain"></span>' if kind in ("rain","snow","storm") else ''
    return f'<div class="weather-scene {kind}"><span class="sun"></span>{cloud}{rain}{bolt}</div>'


# ----------------------------- Session state -----------------------------
if "place_query" not in st.session_state: st.session_state.place_query = "Ludhiana"
if "weather_data" not in st.session_state: st.session_state.weather_data = None
if "location_data" not in st.session_state: st.session_state.location_data = None
if "chat" not in st.session_state: st.session_state.chat = []
if "language" not in st.session_state: st.session_state.language = "English"
if "agent_logs" not in st.session_state: st.session_state.agent_logs = []
if "last_agent_decision" not in st.session_state: st.session_state.last_agent_decision = None

# ----------------------------- Header -----------------------------
top1, top2 = st.columns([4,1])
with top1:
    st.markdown('<div style="display:flex;align-items:center;gap:10px"><div style="font-size:30px">🌦️</div><div><div style="font-family:Space Grotesk;font-size:22px;font-weight:800">Weather<span style="color:#79cfff">GPT</span></div><div style="font-size:11px;color:#8296c5;letter-spacing:.13em">NEXT-GENERATION WEATHER INTELLIGENCE</div></div></div>',unsafe_allow_html=True)
with top2:
    st.session_state.language = st.selectbox("Language",["English","Hindi","Punjabi"],index=["English","Hindi","Punjabi"].index(st.session_state.language),label_visibility="collapsed")


T=LANG[st.session_state.language]

# Persistent navigation rail styled to match the reference dashboard
with st.sidebar:
    st.markdown("""
    <div style="padding:8px 4px 18px;display:flex;align-items:center;gap:10px">
      <div style="font-size:29px">🌐</div>
      <div><div style="font-family:Space Grotesk;font-weight:800;font-size:18px;color:#e9f8ff">WEATHER<span style="color:#43d8ff">GPT</span></div>
      <div style="font-size:9px;letter-spacing:.18em;color:#70a9c9">WEATHER INTELLIGENCE</div></div>
    </div>
    <div style="font-size:10px;letter-spacing:.18em;color:#5bcbe8;margin:8px 4px">COMMAND CENTER</div>
    """, unsafe_allow_html=True)
    st.markdown("🌦️  **Overview**")
    st.markdown("◉  Live Conditions")
    st.markdown("⌁  Forecast & Trends")
    st.markdown("⚠️  Weather Alerts")
    st.markdown("🧠  AI Assistant")
    st.markdown("🎙️  Voice Assistant")
    st.divider()
    st.markdown('<div style="font-size:10px;letter-spacing:.16em;color:#5bcbe8">LIVE STATUS</div>',unsafe_allow_html=True)
    st.markdown('<div style="padding:10px;border:1px solid #17415b;border-radius:12px;background:#081b2b"><span style="color:#5cf0bd">●</span> Weather services<br><span style="font-size:11px;color:#91aac7">Open-Meteo connection</span></div>',unsafe_allow_html=True)
    st.caption("Weather data refreshes when you search or press Refresh.")

# ----------------------------- Landing hero -----------------------------
st.markdown("""
<div class="hero">
 <div class="hero-content">
  <div class="eyebrow">✦ NEXT-GENERATION WEATHER INTELLIGENCE</div>
  <div class="hero-title">Weather, <span class="gradient-text">decoded.</span></div>
  <div class="hero-sub">A live weather command center for current conditions, intelligent forecasts, climate context and practical safety insights — all in one place.</div>
  <div style="margin-top:18px"><span class="pill">◉ Real-time conditions</span><span class="pill">✦ AI weather assistant</span><span class="pill">⌁ Voice enabled</span><span class="pill">◎ 7-day forecast</span></div>
</div>
 <div class="hero-orb-wrap" aria-hidden="true"><div class="hero-orb"><span class="orb-core"></span><span class="orb-spark one"></span><span class="orb-spark two"></span></div></div>
</div>
""",unsafe_allow_html=True)

st.write("")
with st.container():
    s1,s2,s3=st.columns([4,1.2,1.2])
    with s1:
        place_input=st.text_input(T["search"],value=st.session_state.place_query,placeholder="Enter city, e.g. Ludhiana, Delhi, London",label_visibility="collapsed")
    with s2:
        search_clicked=st.button("⌕  Explore weather",use_container_width=True)
    with s3:
        refresh_clicked=st.button("↻  Refresh",use_container_width=True)

if search_clicked or refresh_clicked or st.session_state.weather_data is None:
    query=place_input.strip() if place_input else st.session_state.place_query
    try:
        with st.spinner("Connecting to live weather intelligence..."):
            loc=geocode(query)
            if not loc:
                st.error("Location not found. Try another city name.")
            else:
                data=get_weather(loc["lat"],loc["lon"],loc["tz"])
                st.session_state.location_data=loc
                st.session_state.weather_data=data
                st.session_state.place_query=query
    except requests.RequestException as e:
        st.error(f"Weather service is temporarily unavailable: {e}")
    except Exception as e:
        st.error(f"Could not load weather data. Check your connection and try Refresh. Details: {e}")

loc=st.session_state.location_data
data=st.session_state.weather_data

if loc and data:
    current=data["current"]; daily=data["daily"]; hourly=data["hourly"]
    place=", ".join([x for x in [loc["name"],loc["admin"],loc["country"]] if x])
    desc,icon=weather_desc(current["weather_code"])
    st.write("")
    st.markdown(f'<div class="section-kicker">LIVE CONDITIONS · {html.escape(current.get("time","").replace("T"," "))}</div><div class="section-title">Weather in {html.escape(place)}</div>',unsafe_allow_html=True)
    left,right=st.columns([1.35,2])
    with left:
        st.markdown(f"""
        <div class="panel" style="height:100%">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <div><div class="muted" style="font-size:13px">RIGHT NOW</div><div class="weather-icon">{icon}</div>{weather_scene_html(current["weather_code"])}</div>
            <div style="text-align:right"><div class="muted">{html.escape(desc)}</div><div class="big-temp">{current['temperature_2m']:.0f}°</div><div class="muted">Feels like {current['apparent_temperature']:.0f}°C</div></div>
          </div>
          <hr style="border-color:#293655">
          <div class="muted" style="font-size:13px">A clear view of what's happening outside, right now.</div>
        </div>""",unsafe_allow_html=True)
    with right:
        m1,m2,m3,m4=st.columns(4)
        m1.metric("💧 Humidity",f"{current['relative_humidity_2m']}%")
        m2.metric("💨 Wind",f"{current['wind_speed_10m']:.0f} km/h")
        m3.metric("🌧️ Rain",f"{current['precipitation']:.1f} mm")
        m4.metric("🧭 Direction",f"{current['wind_direction_10m']}°")
        st.write("")
        d1,d2=st.columns(2)
        d1.markdown(f'<div class="panel">🌅 <span class="muted">Sunrise</span><h3 style="margin:5px 0">{daily["sunrise"][0].split("T")[1]}</h3></div>',unsafe_allow_html=True)
        d2.markdown(f'<div class="panel">🌇 <span class="muted">Sunset</span><h3 style="margin:5px 0">{daily["sunset"][0].split("T")[1]}</h3></div>',unsafe_allow_html=True)

    # Historical weather (previous 7 completed days)
    st.write("")
    st.markdown('<div class="section-kicker">CLIMATE CONTEXT</div><div class="section-title">Historical weather · Previous 7 days</div>',unsafe_allow_html=True)
    history_data = None
    try:
        with st.spinner("Retrieving historical observations..."):
            history_data = get_historical_weather(loc["lat"], loc["lon"], loc["tz"], 7)
        hd = history_data.get("daily", {})
        if hd.get("time"):
            hist_df = pd.DataFrame({
                "Date": hd["time"],
                "High °C": hd["temperature_2m_max"],
                "Low °C": hd["temperature_2m_min"],
                "Rain mm": hd["precipitation_sum"],
                "Wind km/h": hd["wind_speed_10m_max"],
            })
            hcol1, hcol2 = st.columns([1.5, 1])
            with hcol1:
                hfig = go.Figure()
                hfig.add_trace(go.Scatter(x=hist_df["Date"], y=hist_df["High °C"], name="Daily high", mode="lines+markers", line=dict(color="#70d6ff", width=3)))
                hfig.add_trace(go.Scatter(x=hist_df["Date"], y=hist_df["Low °C"], name="Daily low", mode="lines+markers", line=dict(color="#a88cff", width=3)))
                hfig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#c9d7f5", height=290, margin=dict(l=8,r=8,t=25,b=8), yaxis=dict(title="°C",gridcolor="rgba(140,160,210,.12)"), xaxis=dict(showgrid=False))
                st.plotly_chart(hfig, use_container_width=True)
            with hcol2:
                st.dataframe(hist_df, use_container_width=True, hide_index=True)
        else:
            st.info("Historical observations are not available for this location/date.")
    except requests.RequestException as hist_error:
        st.warning(f"Historical archive is temporarily unavailable: {hist_error}")

    # Alerts
    st.write("")
    st.markdown(f'<div class="section-kicker">PROACTIVE MONITORING</div><div class="section-title">{T["alerts"]}</div>',unsafe_allow_html=True)
    alerts=make_alerts(current,daily)
    for level,title,message in alerts:
        cls="good" if level=="good" else ""
        st.markdown(f'<div class="alert {cls}"><b>{title}</b><br><span style="font-size:13px">{message}</span></div>',unsafe_allow_html=True)

    # Forecast
    st.write("")
    st.markdown(f'<div class="section-kicker">PLAN AHEAD</div><div class="section-title">{T["forecast"]}</div>',unsafe_allow_html=True)
    cols=st.columns(7)
    for i,c in enumerate(cols):
        day=datetime.fromisoformat(daily["time"][i]).strftime("%a")
        dsc,ico=weather_desc(daily["weather_code"][i])
        with c:
            st.markdown(f"""<div class="forecast-card"><div class="day">{day}</div><div class="ico">{ico}</div><div class="temp">{daily['temperature_2m_max'][i]:.0f}°</div><div class="muted" style="font-size:12px">{daily['temperature_2m_min'][i]:.0f}°</div><div class="muted" style="font-size:10px;margin-top:7px">☔ {daily['precipitation_probability_max'][i]}%</div></div>""",unsafe_allow_html=True)

    # Charts
    st.write("")
    st.markdown('<div class="section-kicker">WEATHER TRENDS</div><div class="section-title">The next 24 hours</div>',unsafe_allow_html=True)
    htimes=hourly["time"][:24]
    htemps=hourly["temperature_2m"][:24]
    hrain=hourly["precipitation_probability"][:24]
    chart1,chart2=st.columns(2)
    with chart1:
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=htimes,y=htemps,mode="lines+markers",name="Temperature",line=dict(color="#6ed5ff",width=3),fill="tozeroy",fillcolor="rgba(74,174,255,.10)"))
        fig.update_layout(title="Hourly temperature (°C)",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#c9d7f5",margin=dict(l=10,r=10,t=45,b=10),height=280,xaxis=dict(showgrid=False,tickfont=dict(size=10)),yaxis=dict(gridcolor="rgba(140,160,210,.12)"))
        st.plotly_chart(fig,use_container_width=True)
    with chart2:
        fig2=go.Figure()
        fig2.add_trace(go.Bar(x=htimes,y=hrain,name="Rain probability",marker_color="#9a82ff"))
        fig2.update_layout(title="Rain probability (%)",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#c9d7f5",margin=dict(l=10,r=10,t=45,b=10),height=280,xaxis=dict(showgrid=False,tickfont=dict(size=10)),yaxis=dict(gridcolor="rgba(140,160,210,.12)",range=[0,100]))
        st.plotly_chart(fig2,use_container_width=True)

    # Agent transparency — populated by actual chatbot and voice requests
    st.write("")
    st.markdown('<div class="section-kicker">AGENTIC WEATHER ENGINE</div><div class="section-title">How WeatherGPT decides</div>',unsafe_allow_html=True)
    latest = st.session_state.last_agent_decision
    if latest:
        with st.container(border=True):
            st.markdown("#### 🧠 Latest live decision")
            st.markdown(f"**User query:** {latest['question']}")
            a1, a2, a3 = st.columns(3)
            a1.metric("Detected intent", latest["intent"].title())
            a2.metric("Selected tool", latest["tool"])
            a3.metric("Decision time", latest["time"])
            st.markdown(f"**Actual data source:** `{latest['source']}`")
            st.caption("Why this route was selected: " + latest["reason"])
            st.caption("Safety retrieval: " + latest["retrieved_topic"])
            with st.expander("View the actual response generated"):
                st.write(latest["response"])
    else:
        st.info("No query processed yet. Ask WeatherGPT below (text or voice); the real routing decision will appear here automatically.")

    with st.expander(f"🧾 Agent execution history ({len(st.session_state.agent_logs)} recent queries)"):
        if st.session_state.agent_logs:
            for n, log in enumerate(reversed(st.session_state.agent_logs), 1):
                st.markdown(f"**{n}. {log['time']} · {log['intent'].title()}** — {log['question']}")
                st.caption(f"Tool: {log['tool']} | Source: {log['source']} | Retrieval: {log['retrieved_topic']}")
                st.divider()
        else:
            st.caption("Execution history will appear after the first chatbot or voice question.")

    # AI assistant
    st.write("")
    st.markdown('<div class="section-kicker">YOUR WEATHER COPILOT</div><div class="section-title">Ask WeatherGPT</div>',unsafe_allow_html=True)
    st.markdown('<div class="ai-orb-label"><span class="ai-orb-dot"></span> WEATHERGPT ASSISTANT · READY TO HELP</div>',unsafe_allow_html=True)
    st.markdown('<div class="muted" style="margin-top:10px;margin-bottom:14px">Ask naturally about today, tomorrow, rain, wind, forecast or safety.</div>',unsafe_allow_html=True)
    for item in st.session_state.chat[-8:]:
        with st.chat_message(item["role"],avatar="🧑‍🚀" if item["role"]=="user" else "🌦️"):
            st.markdown(item["content"])
    question=st.chat_input(T["placeholder"])
    if question:
        st.session_state.chat.append({"role":"user","content":question})
        response=answer_weather(question,loc["name"],current,daily,hourly,st.session_state.language,history_data)
        st.session_state.chat.append({"role":"assistant","content":response})
        st.rerun()

    # Voice
    with st.expander("🎙️ Voice assistant — speak your weather question"):
        audio=st.audio_input("Record your question")
        if audio:
            st.audio(audio)
            if st.button("Transcribe voice",key="transcribe_audio"):
                try:
                    import speech_recognition as sr
                    import io
                    recognizer=sr.Recognizer()
                    with sr.AudioFile(io.BytesIO(audio.getvalue())) as source:
                        voice_audio=recognizer.record(source)
                    locale={"English":"en-IN","Hindi":"hi-IN","Punjabi":"pa-IN"}[st.session_state.language]
                    spoken=recognizer.recognize_google(voice_audio,language=locale)
                    st.success("You said: "+spoken)
                    response=answer_weather(spoken,loc["name"],current,daily,hourly,st.session_state.language,history_data)
                    st.session_state.chat.append({"role":"user","content":spoken})
                    st.session_state.chat.append({"role":"assistant","content":response})
                    st.rerun()
                except ImportError:
                    st.error("Voice transcription needs SpeechRecognition. Run: python -m pip install SpeechRecognition")
                except Exception as e:
                    st.error(f"Could not transcribe audio. Please try again. Details: {e}")

    # Speak the latest assistant answer using the browser voice engine.
    latest_answer = next((m["content"] for m in reversed(st.session_state.chat) if m["role"] == "assistant"), None)
    if latest_answer and st.button("🔊 Speak latest WeatherGPT answer", key="speak_latest_answer"):
        components.html(f"""<script>
        const answer = new SpeechSynthesisUtterance({json.dumps(latest_answer)});
        answer.lang = {json.dumps({'English':'en-IN','Hindi':'hi-IN','Punjabi':'pa-IN'}[st.session_state.language])};
        window.speechSynthesis.cancel(); window.speechSynthesis.speak(answer);
        </script>""", height=0)

    # Browser speech
    if st.button("🔊 Read current weather aloud",key="speak_weather"):
        speech_text=f"In {loc['name']}, it is {current['temperature_2m']:.0f} degrees Celsius, {desc}. Feels like {current['apparent_temperature']:.0f} degrees. Humidity {current['relative_humidity_2m']} percent and wind {current['wind_speed_10m']:.0f} kilometers per hour."
        components.html(f"""<script>const u=new SpeechSynthesisUtterance({json.dumps(speech_text)});u.lang={json.dumps({'English':'en-IN','Hindi':'hi-IN','Punjabi':'pa-IN'}[st.session_state.language])};window.speechSynthesis.cancel();window.speechSynthesis.speak(u);</script>""",height=0)

else:
    st.markdown('<div class="panel"><h3>Welcome to your weather command center</h3><p class="muted">Search for a city above to unlock live conditions, forecasts, alerts and your AI weather assistant.</p></div>',unsafe_allow_html=True)

st.markdown('<div class="footer">WEATHERGPT · Weather intelligence · Open-Meteo live + archive data · Local safety knowledge retrieval</div>',unsafe_allow_html=True)
