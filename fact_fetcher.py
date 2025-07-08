import random
import requests
from bs4 import BeautifulSoup

def get_fact_from_api():
    try:
        print("Fetching from API...")
        res = requests.get("https://uselessfacts.jsph.pl/api/v2/facts/random")
        if res.status_code == 200:
            data = res.json()
            print("API success:", data['text'])
            return data['text']
        else:
            print("API failed:", res.status_code)
    except Exception as e:
        print("API exception:", e)
    return None

def get_fact_from_wikipedia():
    try:
        print("Fetching from Wikipedia...")
        res = requests.get("https://en.wikipedia.org/wiki/Wikipedia:Did_you_know")
        soup = BeautifulSoup(res.text, "html.parser")
        facts = soup.select("div#mp-dyk ul li")
        if facts:
            fact = facts[0].text.strip()
            print("Wikipedia success:", fact)
            return fact
        else:
            print("No facts found on Wikipedia.")
    except Exception as e:
        print("Wikipedia exception:", e)
    return None

def get_fact():
    sources = [get_fact_from_api, get_fact_from_wikipedia]
    random.shuffle(sources)

    for source in sources:
        fact = source()
        if fact:
            return fact

    return "Could not fetch a fact."
