import tweepy
import pandas
import json
from datetime import datetime
import s3fs

def run_twitter_etl():

    access_key = "zoPl35xFgwcyjnKmwS991PDdv"
    access_secret = "3kkRQeayokjyqC7MQ1MZcUv7loN8Cejx0qTg0qZnBUBq3j84an"
    consumer_key = "1158226736745603072-I1pgtfZBZSagjdZxv9IIE0vsCRFdHc"
    consumer_secret = "dL0rTALAXW8LYVkZ0YIoBpkmzAxy5jJo3VeqHr8Ls7GQL"

    # Authenticate to Twitter
    auth = tweepy.OAuthHandler(access_key, access_secret)
    auth.set_access_token(consumer_key, consumer_secret)

    # Create API object
    api = tweepy.API(auth)

    tweets = api.user_timeline(screen_name="JadejaNakul", count=200, include_rts=True, tweet_mode="extended")

    tweet_list = []
    for tweet in tweets:
        text = tweet._json['full_text']

        refined_tweet = {"user": tweet.user.screen_name, "text": text, "created_at": tweet.created_at}
        tweet_list.append(refined_tweet)

    df=pd.DataFrame(tweet_list)
    df.to_csv("tweets.csv", index=False)
    