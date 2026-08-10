import sqlite3
import pandas as pd
import numpy as np

def generate_synthetic_data():
    print("Connecting to database...")
    conn = sqlite3.connect('data/creatorlens.db')
    
    try:
        df = pd.read_sql('SELECT * FROM episodes_raw', conn)
    except Exception as e:
        print("Error reading from database. Run rss_parser.py first!")
        return
        
    np.random.seed(42) # For reproducibility
    
    # 1. Assign Video status (randomly, about 40% of episodes have video)
    df['has_video'] = np.random.choice([0, 1], size=len(df), p=[0.6, 0.4])
    
    # 2. Base metrics
    # Base streams between 10k and 1M
    df['base_streams'] = np.random.randint(10000, 1000000, size=len(df))
    # Base completion rate between 30% and 70%
    df['base_completion_rate'] = np.random.uniform(0.30, 0.70, size=len(df))
    
    # 3. Add Causal Effects (The "Secret Sauce" we want our model to find)
    # Effect 1: Video causes a 15% absolute increase in completion rate
    video_effect_completion = 0.15
    # Effect 2: Video causes a 20% relative increase in streams
    video_effect_streams = 1.20 
    
    df['completion_rate'] = df['base_completion_rate'] + (df['has_video'] * video_effect_completion)
    # Cap at 1.0
    df['completion_rate'] = df['completion_rate'].clip(upper=1.0)
    
    df['total_streams'] = (df['base_streams'] * np.where(df['has_video'] == 1, video_effect_streams, 1.0)).astype(int)
    
    # Add some random noise so it's not perfectly linear
    df['completion_rate'] += np.random.normal(0, 0.05, size=len(df))
    df['completion_rate'] = df['completion_rate'].clip(lower=0.1, upper=1.0)
    
    df['total_streams'] += np.random.normal(0, 5000, size=len(df)).astype(int)
    df['total_streams'] = df['total_streams'].clip(lower=100)
    
    # Save back to database
    print("Saving synthetic metrics to database...")
    df.to_sql('episodes_metrics', conn, if_exists='replace', index=False)
    conn.close()
    
    print(f"Generated synthetic metrics for {len(df)} episodes.")
    print("Injected Causal Effect: Video -> +15% completion rate, +20% streams.")

if __name__ == "__main__":
    generate_synthetic_data()
