import streamlit as st
import pandas as pd
import sqlite3
import os

# Set page config
st.set_page_config(page_title="CreatorLens", page_icon="🎙️", layout="wide")

st.title("🎙️ CreatorLens: Podcast & Video Analytics")
st.markdown("Empowering strategic decision-making through causal inference and AI insights.")

# Function to load data
@st.cache_data
def load_data():
    conn = sqlite3.connect('data/creatorlens.db')
    try:
        df = pd.read_sql('SELECT * FROM episodes_metrics', conn)
    except Exception as e:
        df = pd.DataFrame() # Empty if not yet generated
    conn.close()
    return df

df = load_data()

if df.empty:
    st.warning("No data found! Please run the data pipelines (`rss_parser.py` and `synthetic_generator.py`) to initialize the database.")
    st.stop()

# --- TOP LEVEL METRICS ---
st.header("Global Metrics")
col1, col2, col3, col4 = st.columns(4)

total_episodes = len(df)
total_streams = df['total_streams'].sum()
avg_completion = df['completion_rate'].mean()
video_percent = (df['has_video'].sum() / total_episodes) * 100

col1.metric("Total Episodes", f"{total_episodes}")
col2.metric("Total Streams", f"{total_streams:,.0f}")
col3.metric("Avg Completion Rate", f"{avg_completion*100:.1f}%")
col4.metric("% with Video Component", f"{video_percent:.1f}%")

st.divider()

# --- CAUSAL INFERENCE ---
st.header("🧪 Causal Inference: Impact of Video")
st.markdown("We ran an Ordinary Least Squares (OLS) regression to estimate the **causal impact** of adding a video component to podcasts, controlling for podcast duration and creator-specific baselines.")

try:
    with open('data/causal_findings.txt', 'r') as f:
        causal_text = f.read()
    st.info(f"**Model Output:**\n\n{causal_text}")
except FileNotFoundError:
    st.warning("Causal findings not found. Please run `causal_analysis.py`.")

# Compare video vs non-video visually
col1, col2 = st.columns(2)
with col1:
    st.subheader("Completion Rate by Format")
    chart_data = df.groupby('has_video')['completion_rate'].mean().reset_index()
    chart_data['has_video'] = chart_data['has_video'].map({0: 'Audio Only', 1: 'Video Podcast'})
    st.bar_chart(chart_data.set_index('has_video'))

with col2:
    st.subheader("Streams by Format")
    chart_data_str = df.groupby('has_video')['total_streams'].mean().reset_index()
    chart_data_str['has_video'] = chart_data_str['has_video'].map({0: 'Audio Only', 1: 'Video Podcast'})
    st.bar_chart(chart_data_str.set_index('has_video'))
    
st.divider()

# --- ADDITIONAL INSIGHTS ---
st.header("📊 Additional Podcast Insights")
col3, col4 = st.columns(2)

with col3:
    st.subheader("Total Streams by Show")
    podcast_streams = df.groupby('podcast_name')['total_streams'].sum().reset_index()
    st.bar_chart(podcast_streams.set_index('podcast_name'))

with col4:
    st.subheader("Duration vs. Completion Rate")
    # Map the binary video tag to a readable string for the chart legend
    scatter_df = df[['duration_mins', 'completion_rate', 'has_video']].copy()
    scatter_df['Format'] = scatter_df['has_video'].map({0: 'Audio Only', 1: 'Video Podcast'})
    st.scatter_chart(
        scatter_df,
        x='duration_mins',
        y='completion_rate',
        color='Format'
    )

st.divider()

# --- AI CREATOR PLAYBOOK ---
st.header("🤖 AI Creator Playbook")
st.markdown("This section translates complex data into compelling narratives and practical recommendations using an LLM.")

try:
    with open('data/ai_playbook.txt', 'r') as f:
        playbook_text = f.read()
    st.success(playbook_text)
except FileNotFoundError:
    st.warning("AI Playbook not found. Please run `insights.py` (ensure GEMINI_API_KEY is set in .env).")

st.divider()

# --- RAW DATA ---
st.header("Raw Data Preview")
st.dataframe(df)
