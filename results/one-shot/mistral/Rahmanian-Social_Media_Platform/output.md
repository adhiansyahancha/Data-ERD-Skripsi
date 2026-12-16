Here is the ER diagram for the Twitter-like system in plain-text syntax:

```uml
@startchen

entity User {
  ID <<key>>
  Name
  Age
  ScreenName
  FollowersCount
  FriendsCount
  StatusesCount
  Language
  ProfileImageUrl
  CreatedAt
}

entity Tweet {
  ID <<key>>
  Text
  CreationDate
  Language
  Like
  LikeCount
  Retweet
  RetweetCount
  ParentTweetID
}

entity Hashtag {
  ID <<key>>
  Text
}

entity Mention {
  UserID
  TweetID
}

entity Url {
  ShortUrl
  LongUrl
}

entity Location {
  ID <<key>>
  Latitude
  Longitude
  City
  Country
}

relationship follows {
  FollowedAt
}

relationship contains_hashtag {
}

relationship contains_mention {
}

relationship contains_url {
}

relationship located_in {
}

relationship retweets {
}

User -(0,N)- follows
follows -(0,N)- User

User -(0,N)- contains_mention
contains_mention -(0,N)- Tweet

Tweet -(0,N)- contains_hashtag
contains_hashtag -(0,N)- Hashtag

Tweet -(0,N)- contains_url
contains_url -(0,N)- Url

Tweet -(0,1)- located_in
located_in -(0,N)- Location

Tweet -(0,1)- retweets
retweets -(0,1)- Tweet

@endchen
```

This ER diagram represents the entities, attributes, relationships, and cardinalities required for the Twitter-like system as described.