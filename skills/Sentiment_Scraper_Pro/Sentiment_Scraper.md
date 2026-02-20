# Skill: Sentiment Scraper Pro
Description: Monitors high-impact news (NFP, CPI, FOMC) and social sentiment for XAUUSD.
Instructions:
- Use `browser` tool to check ForexFactory calendar every 30 mins.
- If a "High Impact" news event is within 15 minutes, trigger "Safe Mode".
- Pulse Check: Search X (Twitter) for $GOLD sentiment. If sentiment is < 40%, flag "Bearish Bias".