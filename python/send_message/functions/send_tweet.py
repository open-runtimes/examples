import requests
from requests_oauthlib import OAuth1


def send_tweet(variables, message):
    """Send tweet to Twitter"""

    if not message:
        raise Exception("Missing message")

    consumer_key = variables.get("TWITTER_API_KEY", None)
    consumer_secret = variables.get("TWITTER_API_KEY_SECRET", None)
    access_token = variables.get("TWITTER_ACCESS_TOKEN", None)
    access_token_secret = variables.get("TWITTER_ACCESS_TOKEN_SECRET", None)

    if not consumer_key:
        raise Exception("Missing Twitter consumer key")
    if not consumer_secret:
        raise Exception("Missing Twitter consumer secret")
    if not access_token:
        raise Exception("Missing Twitter access token")
    if not access_token_secret:
        raise Exception("Missing Twitter access token secret")

    try:
        auth = OAuth1(consumer_key, consumer_secret, access_token, access_token_secret)
        response = requests.post(
            "https://api.x.com/2/tweets",
            auth=auth,
            json={"text": message},
            timeout=30,
        )
        response.raise_for_status()
        if not response.json().get("data", {}).get("id"):
            return {"success": False, "message": "Twitter did not return a post ID"}
    except requests.RequestException as e:
        return {"success": False, "message": str(e)}

    return {
        "success": True,
    }
