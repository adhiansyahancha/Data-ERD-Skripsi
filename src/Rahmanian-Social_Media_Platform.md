# Descriptions

We want to design a database for a system similar to Twitter. In this system, we will work with user data, tweets, hashtags, and more. The system should support many users. Each user will have a unique identifier, 'id.' Other important information about users includes: 'name', 'age', 'screen_name', 'followers_count', 'friends_count', 'statuses_count', 'language'. Users can have profile pictures, so a 'profile_image_url' will be stored. We also want to track the date each user was created. Like Twitter, a user can follow other users. Thus, each user can have multiple followers and follow multiple others. The date a user starts following another user should be recorded. Users can create tweets. When a user posts a tweet, some information related to the tweet should be recorded. Each tweet should have an 'id', 'text' (the tweet's content), 'creation_date', and the 'language' it is written in. When a tweet is posted, it can be liked by other users. We want to know if a tweet is liked or not. The 'like' field can be either 1 (liked) or 0 (not liked), and the total 'like_count' should be stored. Users can retweet tweets created by other users. If a tweet is retweeted, we need to record it. If retweeted, the 'retweet' field will be 1, otherwise 0, and the total 'retweet_count' will be stored. If a tweet is a retweet of another tweet, we want to know the parent tweet. For example, if 't2' is a retweet of 'tl', then 'tl' is the parent of 't2'. If a retweet, we need to store the original tweet. Tweets can contain hashtags, identified by text. Each hashtag can be in multiple tweets, and tweets can contain different hashtags. Hashtags are denoted by the '# symbol in text. Users can be mentioned in tweets. We want to track which users are mentioned in each tweet. Mentions are indicated with the @' symbol. Tweets can also contain URLs. We want to store both the short and long forms of URLs. We want to track location information. Each location has a unique identifier, its latitude and longitude, city, and country. Each user must specify their location. Tweets are created in a location, so we are interested in knowing the location of each tweet.

# Reference solution

```json
{
  "EntityTypes": [
    "Hashtag, normal",
    "URL, normal",
    "Tweet, normal",
    "Location, normal",
    "User, normal"
  ],
  "RelationshipTypes": [
    "tweet_hash, normal",
    "tweet_URL, normal",
    "parent, normal",
    "tweet_loc, normal",
    "likes, normal",
    "mentions, normal",
    "posts, normal",
    "follow, normal",
    "user_loc, normal"
  ],
  "assign": [
    "Tweet, tweet_hash, (0,N)",
    "Hashtag, tweet_hash, (0,N)",
    "Tweet, tweet_URL, (0,N)",
    "URL, tweet_URL, (0,1)",
    "Tweet, parent, (0,1)",
    "Tweet, parent, (0,N)",
    "Tweet, tweet_loc, (1,1)",
    "Location, tweet_loc, (0,N)",
    "User, likes, (0,N)",
    "Tweet, likes, (0,N)",
    "Tweet, mentions, (0,N)",
    "User, mentions, (0,N)",
    "User, posts, (0,N)",
    "Tweet, posts, (1,1)",
    "User, user_loc, (1,1)",
    "Location, user_loc, (0,N)",
    "User, follow, (0,N)",
    "User, follow, (0,N)"
  ],
  "has_attribute": [
    "Hashtag, Text, normal",
    "URL, ShortURL, normal",
    "URL, LongURL, normal",
    "Tweet, Language, normal",
    "Tweet, Text, normal",
    "Tweet, LikeCount, normal",
    "Tweet, ID, normal",
    "Tweet, RetweetCount, normal",
    "Tweet, IsRetweeted, normal",
    "Tweet, IsLiked, normal",
    "Location, Country, normal",
    "Location, Longitude, normal",
    "Location, Latitude, normal",
    "Location, City, normal",
    "Location, ID, normal",
    "User, ID, normal",
    "User, Age, normal",
    "User, Name, normal",
    "User, PhotoURL, normal",
    "User, Language, normal",
    "User, ScreenName, normal",
    "User, FollowerCount, derived",
    "User, FriendCount, derived",
    "follow, FollowDate, normal"
  ]
}
```

# Editor's note

ERD acuan ini didasarkan pada `Solution.png`.

# Usage terms

[Mojdeh Rahmanian, Ashkan Sami, and Yanchao Yu](https://doi.org/10.1080/2331186X.2025.2590901) granted them under [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
