import streamlit as st
import pandas as pd
import datetime
import base64
from people_detector import detect_people_stream
from login_page import check_authentication, logout

# --- Page Config ---
st.set_page_config(
    page_title="OLAF",
    page_icon="🏙️",
    layout="wide"
)

# --- Authentication Check ---
if not check_authentication():
    st.stop()  # Stop execution if not authenticated

# --- Helper Function for Background ---
def set_bg_from_local(image_file):
    with open(image_file, "rb") as f:
        encoded_string = base64.b64encode(f.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/archive;base64,{encoded_string}");
            background-size: cover;
            background-position: center 30%;
            background-attachment: fixed;
        }}
        .stApp::before {{
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0, 0, 0, 0.7); 
            z-index: -1;
        }}
        .block-container {{
            padding-top: 2rem !important;
            padding-bottom: 0rem !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# --- Apply Background ---
try:
    set_bg_from_local('background.jpeg')
except FileNotFoundError:
    st.warning("⚠️ 'background.jpeg' not found in folder. Using default dark theme.")

# --- Integrated UI Styling ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Kanit:wght@400;700;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Kanit', sans-serif;
    }

    .stApp {
        color: #f0f0f0;
    }

    .main-title {
        font-family: 'Kanit', sans-serif;
        font-size: 4.2rem !important; 
        font-weight: 900 !important;
        background: -webkit-linear-gradient(#FF9933, #FFFFFF, #138808);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: -20px; 
        letter-spacing: -2px;
        line-height: 1;
    }

    .sub-title {
        font-family: 'Kanit', sans-serif;
        text-align: center;
        font-weight: 700 !important;
        color: #FFFFFF !important;
        font-size: 1.1rem;
        letter-spacing: 2px;
        margin-top: 0px; 
        margin-bottom: 2rem;
        text-transform: uppercase;
    }

    div[data-testid="stMetricValue"] {
        font-weight: 900 !important;
        font-size: 2.2rem !important;
    }
    
    div[data-testid="stVerticalBlock"] > div:has(div.stMetric) {
        background: rgba(255, 255, 255, 0.07);
        border-radius: 20px;
        padding: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(12px);
    }

    .stButton>button {
        width: 100%;
        border-radius: 12px;
        border: none;
        height: 3.5em;
        background: #0052cc; 
        color: white;
        font-family: 'Kanit', sans-serif;
        font-weight: 700;
        font-size: 1.1rem;
        transition: 0.4s;
        text-transform: uppercase;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        background: #003d99;
        box-shadow: 0 10px 20px rgba(0, 82, 204, 0.4);
        color: white;
    }

    .stSelectbox label, .stRadio label {
        font-family: 'Kanit', sans-serif;
        color: #FFFFFF !important; 
        font-weight: 700 !important;
        font-size: 1.1rem !important;
    }
</style>
""", unsafe_allow_html=True)

# --- Data Mapping ---
PLACE_VIDEO_MAP = {
    "Malls 🛍️": {"AMR Mall": "videos/amr.mp4", "Nexus Mall": "videos/nexus.mp4", "Inorbit Mall": "videos/inorbit.mp4", "Forum Mall": "videos/forum.mp4"},
    "Temples 📿": {"Birla Mandir": "videos/birlamandir.mp4", "Chilkur Balaji": "videos/chilkur.mp4", "ISKCON Abids": "videos/iskcon.mp4"},
    "Tourist Places 🏰": {"Charminar": "videos/charminar.mp4", "Golconda Fort": "videos/golconda.mp4", "Hussain Sagar": "videos/hussain_sagar.mp4"},
    "Transit Hubs 🚆": {"Secunderabad Station": "videos/railwayst.mp4", "MGBS Bus Stand": "videos/busstand.mp4"},
    "Cafe ☕": {"Starbucks": "videos/starbucks.mp4", "Belloso Cafe": "videos/belloso.mp4"},
    "Others 🌳": {"Zoo Park": "videos/zoo.mp4"}
}

CATEGORY_LIMITS = {
    "Malls 🛍️": {"min": 10, "max": 50}, "Temples 📿": {"min": 20, "max": 50},
    "Tourist Places 🏰": {"min": 50, "max": 150}, "Transit Hubs 🚆": {"min": 50, "max": 150},
    "Cafe ☕": {"min": 10, "max": 30}, "Others 🌳": {"min": 10, "max": 40}
}

def get_recommendation(count, category):
    limits = CATEGORY_LIMITS[category]
    if count < limits["min"]:
        return "Chill 🧊", "🟢 Bindaas Jao!", "Hardly anyone there.", "Right Now!"
    elif count <= limits["max"]:
        return "Thoda Crowd 🚶", "🟡 Soch Lo!", "Moderate rush.", "In 2-3 hours"
    else:
        return "Full Rush 🔥", "🔴 Rehne Do!", "It's packed!", "Early Tomorrow"

# --- Header with User Info and Logout ---
header_col1, header_col2 = st.columns([3, 1])
with header_col1:
    st.markdown('<h1 class="main-title">OLAF</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">DEKHO. SOCHO. PHIR NIKLO! 🚀</p>', unsafe_allow_html=True)
with header_col2:
    st.write("")  # Spacing
    if st.session_state.get('user_info'):
        user_info = st.session_state.user_info
        st.markdown(f"""
        <div style="text-align: right; padding: 1rem; background: rgba(255, 255, 255, 0.05); 
                    border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.1);">
            <p style="margin: 0; color: rgba(255, 255, 255, 0.9); font-weight: 600;">
                👤 {st.session_state.get('username', 'User')}
            </p>
            <p style="margin: 0.3rem 0 0 0; color: rgba(255, 255, 255, 0.6); font-size: 0.85rem;">
                {user_info.get('email', '')}
            </p>
        </div>
        """, unsafe_allow_html=True)
    if st.button("🚪 Logout", key="logout_btn", use_container_width=True):
        logout()
        st.rerun()

st.markdown("---")

with st.container():
    col_a, col_b = st.columns(2)
    with col_a:
        category = st.selectbox("What is the mood today?", ["Select category"] + list(PLACE_VIDEO_MAP.keys()))
    with col_b:
        if category != "Select category":
            place = st.selectbox("Pick the spot", ["Select place"] + list(PLACE_VIDEO_MAP[category].keys()))
        else:
            place = st.selectbox("Pick the spot", ["First select a category"])

    st.write("") 
    btn_left, btn_mid, btn_right = st.columns([1.8, 1, 1.2])
    with btn_mid:
        start = st.button("LETS SEE!!")

# --- Logic & Session Management ---
if "analysis_running" not in st.session_state: st.session_state.analysis_running = False
if "analysis_done" not in st.session_state: st.session_state.analysis_done = False

if start:
    if category == "Select category" or place == "Select place":
        st.error("Select a Place first! ")
    else:
        st.session_state.analysis_running = True
        st.session_state.analysis_done = False

# --- Results Section ---
if st.session_state.analysis_running:
    c1, c2 = st.columns([1.5, 1])
    with c1:
        video_placeholder = st.empty()
    with c2:
        m1, m2 = st.empty(), st.empty()
        prog = st.empty()
        
    video_path = PLACE_VIDEO_MAP[category][place]
    for frame, count in detect_people_stream(video_path):
        density, signal, advice, best_time = get_recommendation(count, category)
        video_placeholder.image(frame, channels="RGB", use_container_width=True)
        m1.metric("People Spotted", f"{count}")
        m2.metric("Vibe Check", density, delta=signal)
        prog.progress(min(count/CATEGORY_LIMITS[category]["max"], 1.0))

    st.session_state.final_count = count
    st.session_state.analysis_running = False
    st.session_state.analysis_done = True

# --- FINAL DECISION BLOCK ---
if st.session_state.analysis_done:
    st.markdown("---")
    res_col1, res_col2, res_col3 = st.columns(3)
    density, signal, advice, best_time = get_recommendation(st.session_state.final_count, category)
    with res_col1: st.info(f"Verdict: {signal}")
    with res_col2: st.success(f"Advice: {advice}")
    with res_col3: st.warning(f"Time: {best_time}")

    st.write("")
    # Decision Block with NO DEFAULT SELECTION
    st.markdown("### 🗺️ What decided?")
    decision = st.radio(
        "Final Call:",
        ["Will go 🚩", "Lets see 🧐", "Nah, other time 🏠"],
        index=None, # This removes the default check
        horizontal=True,
        label_visibility="collapsed"
    )
    
    if decision == "Will go 🚩":
        st.success("Toh Chalo! Have a safe trip. 🚗")
    elif decision == "Lets see 🧐":
        st.info("Taking your time? Keep checking for updates! 📈")
    elif decision == "Nah, other time 🏠":
        st.error("Smart choice. Stay home, stay cozy! ☕")