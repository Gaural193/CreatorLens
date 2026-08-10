import sqlite3
import pandas as pd
import statsmodels.formula.api as smf
import os

def run_causal_analysis():
    conn = sqlite3.connect('data/creatorlens.db')
    try:
        df = pd.read_sql('SELECT * FROM episodes_metrics', conn)
    except Exception as e:
        print("Error reading from database. Run synthetic_generator.py first!")
        return None
        
    print(f"Loaded {len(df)} episodes for causal analysis.")
    
    # We want to estimate the causal effect of 'has_video' on 'completion_rate'
    # We'll use a simple Ordinary Least Squares (OLS) regression controlling for podcast_name and duration
    
    # Formula: completion_rate ~ has_video + duration_mins + C(podcast_name)
    model = smf.ols('completion_rate ~ has_video + duration_mins + C(podcast_name)', data=df).fit()
    
    print("\n--- Causal Inference Summary ---")
    print(model.summary().tables[1])
    
    # Extract the causal impact of video
    video_coef = model.params.get('has_video', 0)
    p_value = model.pvalues.get('has_video', 1)
    
    print("\n--- Key Finding ---")
    if p_value < 0.05:
        print(f"Statistically Significant! Video causes a {video_coef*100:.2f}% change in completion rate.")
    else:
        print("No statistically significant impact of video found.")
        
    # Save the key finding to a text file so the AI insight generator can read it easily
    os.makedirs('data', exist_ok=True)
    with open('data/causal_findings.txt', 'w') as f:
        f.write(f"Causal Effect of Video on Completion Rate: {video_coef*100:.2f}%\n")
        f.write(f"P-value: {p_value:.4f}\n")
        
    conn.close()
    return video_coef, p_value

if __name__ == "__main__":
    run_causal_analysis()
