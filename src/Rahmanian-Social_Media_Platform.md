# Teks deskripsi

We want to design a database for a system similar to Twitter. In this system, we will work with user data, tweets, hashtags, and more. This is an individual project. System Requirements: The system should support many users. Each user will have a unique identifier, "id." Other important information about users includes: 'name', 'age', 'screen_name', 'followers_count', 'friends_count', 'statuses_count', 'language'. Users can have profile pictures, so a 'profile_image_url' will be stored. We also want to track the date each user was created. Like Twitter, a user can follow other users. Thus, each user can have multiple followers and follow multiple others. The date a user starts following another user should be recorded. Users can create tweets. When a user posts a tweet, some information related to the tweet should be recorded. Each tweet should have an "id, " "text" (the tweet's content), 'creation_date', and the 'language' it is written in. When a tweet is posted, it can be liked by other users. We want to know if a tweet is liked or not. The 'like' field can be either 1 (liked) or 0 (not liked), and the total 'like_count' should be stored. Users can retweet tweets created by other users. If a tweet is retweeted, we need to record it. If retweeted, the 'retweet' field will be 1, otherwise 0, and the total 'retweet_count' will be stored. If a tweet is a retweet of another tweet, we want to know the parent tweet. For example, if 't2' is a retweet of 'tl', then 'tl' is the parent of 't2'. If a retweet, we need to store the original tweet. Tweets can contain hashtags, identified by text. Each hashtag can be in multiple tweets, and tweets can contain different hashtags. Hashtags are denoted by the '# symbol in text. Users can be mentioned in tweets. We want to track which users are mentioned in each tweet. Mentions are indicated with the @' symbol. Tweets can also contain URLs. We want to store both the short and long forms of URLs. We want to track location information. Each location has a unique identifier, its latitude and longitude, city, and country. Each user must specify their location. Tweets are created in a location, so we are interested in knowing the location of each tweet.

# ERD Acuan
Berdasarkan `Solution.png`
```uml
@startchen
entity Hashtag {
Text
}
entity URL {
ShortURL
LongURL
}
entity Tweet {
Language
Text
LikeCount
ID
RetweetCount
IsRetweeted
IsLiked
}
entity Location {
Country
Longitude
Latitude
City
ID
}
entity User {
ID
Age
Name
PhotoURL
Language
ScreenName
}

relationship tweet_hash {
}
relationship tweet_URL {
}
relationship parent {
}
relationship tweet_loc {
}
relationship likes {
}
relationship mentions {
}
relationship posts {
}
relationship follow {
FollowDate
}
relationship user_loc {
}

Hashtag -N- tweet_hash
tweet_hash -N- Tweet

URL -1- tweet_URL
tweet_URL -N- Tweet

Tweet -N- parent
parent -1- Tweet

Tweet -N- tweet_loc
tweet_loc -1- Location

Tweet -N- likes
likes -N- User

Tweet -N- mentions
mentions -N- User

Tweet -N- posts
posts -1- User

Location -1- user_loc
user_loc -N- User

User -N- follow
follow -N- User
@endchen
```

# ERD alternatif
Berdasarkan `11.png`
```uml
@startchen
entity Hashtag {
Text
}
entity URL {
ShortURL
LongURL
}
entity Tweet {
ID <<key>>
Language
Text
LikeCount
RetweetCount
IsRetweeted
IsLiked
}
entity Location {
ID <<key>>
Longitude
Latitude
Country
City
}
entity User {
ID <<key>>
Age
Name
ProfileImageURL
Language
ScreenName
FollowerCount
FriendCount
}

relationship follow {
FollowDate
}
relationship located_in {
}
relationship created_in {
}
relationship mentions {
}
relationship posts {
}
relationship likes {
}
relationship writes {
}
relationship has {
}

User -N- follow
follow -N- User

User -N- located_in
located_in -1- Location

User -N- mentions
mentions -N- Tweet

User -1- posts
posts -N- Tweet

User -N- likes
likes -N- Tweet

Tweet -N- created_in
created_in -1- Location

Tweet -N- writes
writes -N- Hashtag

Tweet -N- has
has -N- URL
@endchen
```


# Lisensi

[Mojdeh Rahmanian , Ashkan Sami dan Yanchao Yu](https://doi.org/10.1080/2331186X.2025.2590901) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
