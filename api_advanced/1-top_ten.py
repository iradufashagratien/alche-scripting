#!/usr/bin/python3
"""Prints the titles of the first 10 hot posts of a subreddit."""
import requests

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) "
                         "AppleWebKit/537.36 (KHTML, like Gecko) "
                         "Chrome/120.0 Safari/537.36"}


def top_ten(subreddit):
    """Prints the first 10 hot post titles, or None if the subreddit is bad."""
    url = "https://old.reddit.com/r/{}/hot.json".format(subreddit)
    try:
        response = requests.get(url, headers=HEADERS, params={"limit": 10},
                                allow_redirects=False, timeout=10)
        posts = response.json().get("data", {}).get("children", [])
    except (requests.RequestException, ValueError):
        posts = []
    if not posts:
        print(None)
        return
    for post in posts:
        print(post.get("data", {}).get("title"))
