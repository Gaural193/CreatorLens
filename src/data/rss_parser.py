import feedparser
import pandas as pd
import sqlite3
import os
from datetime import datetime

# Sample Top Podcasts RSS Feeds
PODCAST_FEEDS = {
    "Huberman Lab": "https://feeds.megaphone.fm/hubermanlab",
    "Lex Fridman": "https://lexfridman.com/feed/podcast/",
    "The Daily": "https://feeds.simplecast.com/54nAGcIl",
    "My First Million": "https://feeds.megaphone.fm/HS8473723326"
}

def parse_feeds():
    episodes = []
    
    print("Fetching RSS feeds...")
    for podcast_name, feed_url in PODCAST_FEEDS.items():
        print(f"Parsing {podcast_name}...")
        feed = feedparser.parse(feed_url)
        
        # Take up to 50 recent episodes per podcast
        for entry in feed.entries[:50]:
            episodes.append({
                "podcast_name": podcast_name,
                "episode_title": entry.title,
                "published_date": entry.published,
                "duration_str": entry.get("itunes_duration", "0"),
                "description": entry.get("summary", "")[:500] # truncate
            })
            
    df = pd.DataFrame(episodes)
    
    # Basic cleaning
    # Convert duration to minutes
    def parse_duration(d):
        if not d: return 0
        parts = str(d).split(':')
        if len(parts) == 3:
            return int(parts[0]) * 60 + int(parts[1]) + int(parts[2])/60
        elif len(parts) == 2:
            return int(parts[0]) + int(parts[1])/60
        else:
            try:
                return int(d) / 60
            except:
                return 0
                
    df['duration_mins'] = df['duration_str'].apply(parse_duration)
    
    # Save to SQLite
    os.makedirs('data', exist_ok=True)
    conn = sqlite3.connect('data/creatorlens.db')
    df.to_sql('episodes_raw', conn, if_exists='replace', index=False)
    conn.close()
    print(f"Saved {len(df)} episodes to database.")
    
    return df

if __name__ == "__main__":
    parse_feeds()
