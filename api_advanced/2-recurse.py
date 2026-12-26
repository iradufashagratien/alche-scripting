#!/usr/bin/python3
"""Recursively queries the Reddit API for all hot post titles."""
import requests

HEADERS = {"User-Agent": "linux:alche.reddit:v1.0 (by /u/alche_dev)"}


def recurse(subreddit, hot_list=None, after=None):
    """Returns the titles of all hot posts, or None if there are no results."""
    if hot_list is None:
        hot_list = []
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
    hot_list = hot_list + [child.get("data", {}).get("title")
                           for child in data.get("children", [])]
    after = data.get("after")
    if after:
        return recurse(subreddit, hot_list, after)
    return hot_list if hot_list else None
