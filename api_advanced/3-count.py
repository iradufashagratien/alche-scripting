#!/usr/bin/python3
"""Recursively counts keywords in the hot post titles of a subreddit."""
import requests

HEADERS = {"User-Agent": "linux:alche.reddit:v1.0 (by /u/alche_dev)"}


def count_words(subreddit, word_list, after=None, counts=None):
    """Prints a sorted count of the given keywords found in hot titles."""
    if counts is None:
        counts = {}
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    response = requests.get(url, headers=HEADERS,
                            params={"limit": 100, "after": after},
                            allow_redirects=False, timeout=10)
    data = {}
    if response.status_code == 200:
        try:
            data = response.json().get("data", {})
        except ValueError:
            data = {}
    titles = [child.get("data", {}).get("title", "")
              for child in data.get("children", [])]
    words = " ".join(titles).lower().split()
    keywords = [word.lower() for word in word_list]
    counts = {word: counts.get(word, 0) +
              words.count(word) * keywords.count(word)
              for word in set(keywords)}
    after = data.get("after")
    if after:
        return count_words(subreddit, word_list, after, counts)
    results = sorted([(word, total) for word, total in counts.items()
                      if total > 0], key=lambda item: (-item[1], item[0]))
    if results:
        print("\n".join("{}: {}".format(word, total)
                        for word, total in results))
