# api_advanced

Python scripts that query the Reddit API using the Requests module.

## Files

* 0-subs.py : returns the number of subscribers of a subreddit
* 1-top_ten.py : prints the titles of the first 10 hot posts of a subreddit
* 2-recurse.py : recursive function returning the titles of all hot posts
* 3-count.py : recursive function counting keywords in all hot post titles

## Notes

* A custom User Agent is set and redirects are not followed.
* An invalid subreddit returns 0 (task 0), prints None (task 1), returns None
  (task 2) or prints nothing (task 3).
