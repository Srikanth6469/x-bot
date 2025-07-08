# main.py

from fact_fetcher import get_fact
from twitterbot import post_to_x_api
from log_util import log_post
import time

def run_batch(n=10, interval_minutes=60):
    for i in range(n):
        fact = get_fact()

        if not fact:
            print(f"❌ No fact available for post #{i+1}. Skipping.")
            continue

        if len(fact) > 280:
            print(f"⚠️ Fact too long ({len(fact)} chars). Skipping:\n{fact}\n")
            continue

        print(f"\n📤 Posting fact #{i+1}:\n{fact}\n")
        success = post_to_x_api(fact)

        if success:
            log_post(fact)
            print("✅ Posted and logged.")
        else:
            print("❌ Post failed. Not logged.")

        if i < n - 1:
            print(f"⏳ Waiting {interval_minutes} minutes until next post...")
            time.sleep(interval_minutes * 60)

if __name__ == "__main__":
    run_batch(n=10, interval_minutes=60)
