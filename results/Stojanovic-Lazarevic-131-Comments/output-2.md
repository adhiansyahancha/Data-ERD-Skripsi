```uml
@startchen

entity User {
}

entity Post {
}

entity Comment {
  ID <<key>>
  Content
  PublicationTime
}

relationship publishes {
}

relationship writes {
}

relationship replies_to {
}

User -(1,N)- publishes
publishes -(0,N)- Post

Post -(1,N)- writes
writes -(1,1)- Comment

Comment -(0,N)- replies_to
replies_to -(0,1)- Comment

@endchen
```