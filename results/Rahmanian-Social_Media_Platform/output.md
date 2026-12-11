```uml
@startchen

entity User {
  id <<key>>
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
  id <<key>>
  Text
  CreationDate
  Language
  Like
  LikeCount
  Retweet
  RetweetCount
}

entity Hashtag {
  Text <<key>>
}

entity Location {
  Id <<key>>
  Latitude
  Longitude
  City
  Country
}

relationship follows {
  Date
}

relationship creates {
}

relationship likes {
}

relationship retweets {
}

relationship contains_hashtag {
}

relationship mentions {
}

relationship located_at {
}

User -(0,N)- follows
follows -(0,N)- User

User -(0,N)- creates
creates -(1,1)- Tweet

User -(0,N)- likes
likes -(1,1)- Tweet

Tweet -(0,N)- retweets
retweets -(1,1)- Tweet

Tweet -(0,N)- contains_hashtag
contains_hashtag -(0,N)- Hashtag

Tweet -(0,N)- mentions
mentions -(1,1)- User

Tweet -(1,1)- located_at
located_at -(0,N)- Location

User -(1,1)- located_at

@endchen
```