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
  created_date
}

entity Tweet {
  id <<key>>
  text
  creation_date
  language
  like
  like_count
  retweet
  retweet_count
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

relationship follows {
  date
}

relationship creates {
}

relationship likes {
}

relationship retweets {
}

relationship contains {
}

relationship mentions {
}

relationship specifies {
}

relationship located_in {
}

User -(0,N)- follows
follows -(0,N)- User

User -(0,N)- creates
creates -(1,1)- Tweet

User -(0,N)- likes
likes -(1,1)- Tweet

Tweet -(0,N)- retweets
retweets -(1,1)- Tweet

Tweet -(0,N)- contains
contains -(0,N)- Hashtag

Tweet -(0,N)- mentions
mentions -(1,1)- User

User -(1,1)- specifies
specifies -(1,1)- Location

Tweet -(0,N)- located_in
located_in -(1,1)- Location

@endchen
```