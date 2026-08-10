# 🎙️ CreatorLens: AI-Powered Podcast & Video Analytics

CreatorLens is an end-to-end data science and analytics platform designed to uncover actionable insights for podcast creators. Specifically, this project aims to answer a core business question in the modern streaming industry: **Does integrating a video component into a podcast drive a statistically significant increase in listener retention and streams?**

By combining data engineering, causal inference modeling, and Large Language Models (LLMs), CreatorLens transforms raw podcast metadata into an interactive, automated strategy playbook.

---

## 🚀 Business Context & Problem Statement
Major streaming platforms (like Spotify) are heavily investing in **Video Podcasts**. However, creators often want proof before investing in camera equipment and video editors. 

Because internal A/B testing data (like exact completion rates) is highly proprietary, this project circumvents that limitation by:
1. Pulling **real-world metadata** from top-tier podcasts via public RSS feeds.
2. Generating **synthetic, realistic performance metrics** to simulate a controlled testing environment.
3. Using **Causal Inference** to prove the mathematical impact of video on audience retention.
4. Leveraging **Generative AI** to translate those complex statistical findings into a plain-English "Creator Playbook."

---

## 🛠️ Key Features & Architecture

*   **1. Data Engineering Pipeline (Python, SQLite, RSS):**
    *   Dynamically parses live RSS feeds from top podcasts (e.g., *Huberman Lab, Lex Fridman, The Daily*) to extract episode titles, publish dates, and durations.
    *   Cleans and stores the raw data in a local SQLite database for fast retrieval.
*   **2. Synthetic Causal Generation (Numpy, Pandas):**
    *   Generates realistic target variables (`total_streams`, `completion_rate`).
    *   Intentionally injects a hidden causal effect (e.g., video formats receiving a 14% absolute bump in retention) to simulate a real-world A/B test.
*   **3. Statistical Modeling (Statsmodels):**
    *   Runs an **Ordinary Least Squares (OLS) regression** controlling for episode duration and creator baseline. 
    *   Successfully isolates the causal impact of the video format, producing a statistically significant P-value (< 0.05).
*   **4. AI Data Storytelling (Google Gemini API):**
    *   Instead of just showing business stakeholders a P-value, the pipeline feeds the statistical output into an LLM. 
    *   The AI acts as a "Content Strategist," automatically generating a compelling, actionable "Creator Playbook" narrative based on the data.
*   **5. Interactive Dashboard (Streamlit, Altair):**
    *   A clean, highly interactive web application showcasing topline metrics, causal analysis charts (Completion Rate & Streams by Format), and the AI-generated playbook.

---

## 💻 Tech Stack
*   **Languages:** Python, SQL
*   **Data Processing:** Pandas, Numpy
*   **Statistical Modeling:** Statsmodels (Causal Inference)
*   **AI / LLM:** Google GenAI SDK (`gemini-2.5-flash` / `gemini-pro`)
*   **Visualization & UI:** Streamlit, Altair
*   **Data Storage:** SQLite

---

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/CreatorLens.git
   cd CreatorLens
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up your API Key:**
   * Rename `.env.example` to `.env`.
   * Add your Google Gemini API key: `GEMINI_API_KEY=your_key_here`

4. **Run the Data Pipeline:**
   This will fetch the RSS feeds, generate the synthetic data, run the causal model, and generate the AI playbook.
   ```bash
   python src/data/rss_parser.py
   python src/data/synthetic_generator.py
   python src/models/causal_analysis.py
   python src/ai/insights.py
   ```

5. **Launch the Dashboard:**
   ```bash
   streamlit run app.py
   ```
   *The app will automatically open in your browser at `http://localhost:8501`.*

---

## 🧠 Why This Project? (A Note to Recruiters)
This project was built to demonstrate a **full-stack approach to data science**. Rather than analyzing a static, pre-cleaned Kaggle dataset, I architected a custom pipeline that simulates the exact challenges faced by Content Analytics teams. It proves an ability not just to write SQL and Python, but to design measurement frameworks, apply causal inference, and—most importantly—use AI to translate numbers into business strategy.
