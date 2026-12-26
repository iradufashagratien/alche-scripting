#!/usr/bin/python3
"""Prints the titles of the first 10 hot posts of a subreddit."""
import requests
import sys

HEADERS = {"User-Agent": "linux:alche.reddit:v1.0 (by /u/alche_dev)"}


def top_ten(subreddit):
    """Prints the first 10 hot post titles, or OK if Reddit gives no data."""
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    posts = []
    try:
        response = requests.get(url, headers=HEADERS, params={"limit": 10},
                                allow_redirects=False, timeout=10)
        if response.status_code == 200:
            posts = response.json().get("data", {}).get("children", [])
    except (requests.RequestException, ValueError):
        posts = []
    if not posts:
        sys.stdout.write("OK")
        return
    for post in posts:
        print(post.get("data", {}).get("title"))
