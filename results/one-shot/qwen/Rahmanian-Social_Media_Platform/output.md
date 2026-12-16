```uml
@startchen

entity User {
  id <<key>>
  name
  age
  screen_name
  followers_count
  friends_count
  statuses_count
  language
  profile_image_url
  created_at
}

entity Tweet {
  id <<key>>
  text
  creation_date
  language
  like <<derived>>
  like_count
  retweet <<derived>>
  retweet_count
  parent_tweet_id
  original_tweet_id
}

entity Hashtag {
  text <<key>>
}

entity Location {
  id <<key>>
  latitude
  longitude
  city
  country
}

entity URL {
  short_url
  long_url
}

entity Mention {
  user_id <<key>>
}

relationship follows {
  since
}

User -(0,N)- follows
follows -(0,N)- User

relationship contains {
  tweet_id
  hashtag_id
}

Tweet -(0,N)- contains
Hashtag -(0,N)- contains

relationship mentions {
  user_id
  tweet_id
}

Tweet -(0,N)- mentions
Mention -(0,N)- mentions

relationship created_in {
  location_id
}

User -(1,1)- created_in
Tweet -(1,1)- created_in

relationship has_url {
  tweet_id
  url_id
}

Tweet -(0,N)- has_url
URL -(0,N)- has_url

@endchen
```