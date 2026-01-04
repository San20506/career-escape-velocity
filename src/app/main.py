import streamlit as st
import pandas as pd
import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.features.generator import generate_synthetic_data
from src.model.predictor import FlightRiskPredictor

st.set_page_config(page_title="Career Escape Velocity", page_icon="🧶", layout="wide")

# Custom CSS for that "Relationship Archaeology" vibe
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .big-metric {
        font-size: 4rem !important;
        font-weight: 800;
        color: #ff4b4b;
    }
    .ghost-text {
        font-family: 'Courier New', monospace;
        color: #88c0d0;
        font-style: italic;
    }
    .stSlider > div > div > div > div {
        background-color: #ff4b4b;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    df = generate_synthetic_data(2000)
    predictor = FlightRiskPredictor()
    predictor.train(df)
    return predictor

predictor = load_model()

st.title("Career Escape Velocity 🧶")
st.markdown("### *We know you're leaving before you do.*")
st.divider()

col_input, col_result = st.columns([1, 1.5])

with col_input:
    st.subheader("Behavioral Artifacts")
    st.caption("Digging through the digital evidence...")
    
    linkedin = st.slider("LinkedIn Activity Score (0-100)", 0, 100, 15, help="Spikes indicate active networking or profile polishing.")
    resume_days = st.number_input("Days Since Resume Update", 0, 3000, 365, help="Lower is suspicious.")
    calendar_blocks = st.slider("Private Calendar Blocks (per week)", 0, 20, 2, help="Mystery meetings usually mean interviews.")
    slack_latency = st.slider("Slack Response Latency (min)", 1, 240, 5, help="How long until you tab back?")
    github_weekend = st.slider("Weekend GitHub Commits", 0, 10, 1, help="Zero usually means you've mentally checked out.")
    salary_search = st.number_input("Salary Research Hits (Monthly)", 0, 100, 0, help="Glassdoor, Levels.fyi checking.")

    input_data = {
        "linkedin_activity": linkedin,
        "days_since_resume_update": resume_days,
        "private_calendar_blocks": calendar_blocks,
        "slack_response_latency": slack_latency,
        "github_commits_weekend": github_weekend,
        "salary_research_hits": salary_search
    }

prediction = predictor.predict(input_data)
risk_score = prediction['flight_risk_score']
days_left = prediction['days_until_departure']

with col_result:
    st.subheader("The Verdict")
    
    # Calculate "Relationship Status"
    status_text = ""
    if risk_score > 80:
        status_text = "💔 It's Over (They Just Don't Know It Yet)"
        color = "#ff4b4b" # Red
        commentary = "Your body is in the chair, but your soul is already onboarding somewhere else. You've stopped arguing in meetings because you don't care about the outcome. It's not burnout, it's apathy."
    elif risk_score > 50:
        status_text = "⚠️ It's Complicated"
        color = "#ffa500" # Orange
        commentary = "You're browsing Zillow for a new life. You haven't signed an offer, but you're definitely taking calls. Small annoyances are starting to feel like dealbreakers."
    else:
        status_text = "💚 Still Honeymooning"
        color = "#00cc66" # Green
        commentary = "You're safe. You actually believe in the Q3 roadmap. Cute."

    st.markdown(f"<h3 style='color: {color};'>{status_text}</h3>", unsafe_allow_html=True)
    
    m1, m2 = st.columns(2)
    with m1:
        st.metric("Flight Risk Score", f"{risk_score}%")
    with m2:
        st.metric("Estimated Days Remaining", f"{days_left} days")
    
    st.markdown(f"<p class='ghost-text'>\"{commentary}\"</p>", unsafe_allow_html=True)
    
    st.divider()
    st.subheader("The Evidence Locker")
    fig = predictor.plot_importance()
    if fig:
        st.pyplot(fig)
    
    st.warning("Prediction based on 2,000 synthetic relationship simulations.")
