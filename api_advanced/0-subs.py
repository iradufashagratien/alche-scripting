#!/usr/bin/python3
"""Queries the Reddit API for the subscribers of a subreddit."""
import requests

HEADERS = {"User-Agent": "linux:alche.reddit:v1.0 (by /u/alche_dev)"}


def number_of_subscribers(subreddit):
    """Returns the number of subscribers, or 0 if the subreddit is invalid."""
    url = "https://www.reddit.com/r/{}/about.json".format(subreddit)
    response = requests.get(url, headers=HEADERS, allow_redirects=False,
                            timeout=10)
    if response.status_code != 200:
        return 0
    try:
        return response.json().get("data", {}).get("subscribers", 0)
    except ValueError:
        return 0
