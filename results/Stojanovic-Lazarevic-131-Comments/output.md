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

User -(1,N)- writes
writes -(1,N)- Comment

Post -(0,N)- writes

Comment -(0,1)- replies_to
replies_to -(0,N)- Comment

@endchen
```