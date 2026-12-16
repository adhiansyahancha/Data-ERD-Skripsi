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

relationship follows {
  since
}

User -(0,N)- follows
follows -(0,N)- User

entity Tweet {
  id <<key>>
  text
  creation_date
  language
  like <<derived>>
  like_count
  retweet <<derived>>
  retweet_count
  parent_tweet
  original_tweet
}

relationship likes {
  like_value
}

Tweet -(0,1)- likes
likes -(0,N)- Tweet

relationship retweets {
  original_tweet
}

Tweet -(0,1)- retweets
retweets -(0,N)- Tweet

entity Hashtag {
  text
}

relationship contains {
}

Tweet -(0,N)- contains
contains -(0,N)- Hashtag

entity Mention {
  text
}

relationship mentioned_in {
}

Tweet -(0,N)- mentioned_in
mentioned_in -(0,N)- Mention

entity URL {
  short_form
  long_form
}

relationship contains_url {
}

Tweet -(0,N)- contains_url
contains_url -(0,N)- URL

entity Location {
  id <<key>>
  latitude
  longitude
  city
  country
}

relationship located_in {
}

User -(1,1)- located_in
Tweet -(1,1)- located_in

@endchen
```