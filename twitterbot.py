# file: x_api_poster.py

import tweepy
import os
from dotenv import load_dotenv

load_dotenv(override=True)

# Load all credentials
BEARER_TOKEN = os.getenv("BEARER_TOKEN")
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
ACCESS_TOKEN_SECRET = os.getenv("ACCESS_TOKEN_SECRET")

# Initialize Tweepy Client (v2)
client = tweepy.Client(
    consumer_key=API_KEY,
    consumer_secret=API_SECRET,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_TOKEN_SECRET
)


def post_to_x_api(text):
    try:
        response = client.create_tweet(text=text)
        print("🚀 Tweet posted: https://x.com/_Un_fait/status/" + response.data["id"])
        return True
    except Exception as e:
        print("❌ Failed to post tweet:", e)
        return False
  