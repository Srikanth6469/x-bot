# log_util.py

import csv
from datetime import datetime
import os

def log_post(fact):
    log_file = "tweets_log.csv"
    file_exists = os.path.isfile(log_file)

    with open(log_file, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "Fact"])
        writer.writerow([datetime.now().isoformat(), fact])
