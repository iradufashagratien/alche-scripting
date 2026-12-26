#!/usr/bin/python3
"""Recursively queries the Reddit API for all hot post titles."""
import requests


def recurse(subreddit, hot_list=None, after=None):
    """Returns a list of all hot post titles, or None if invalid subreddit."""
    if hot_list is None:
        hot_list = []
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {"User-Agent": "linux:alche.api_advanced:v1.0 (by /u/alche_dev)"}
    params = {"limit": 100}
    if after:
        params["after"] = after
    response = requests.get(url, headers=headers, params=params,
                            allow_redirects=False)
    if response.status_code != 200:
        return hot_list if after else None
    try:
        data = response.json().get("data", {})
    except ValueError:
        return hot_list if after else None
    for post in data.get("children", []):
        hot_list.append(post.get("data", {}).get("title"))
    after = data.get("after")
    if after is None:
        return hot_list
    return recurse(subreddit, hot_list, after)
