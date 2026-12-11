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

relationship publish {
}

relationship leave_comment {
}

relationship reply_to {
}

User -(1,N)- publish
publish -(1,N)- Post

Post -(1,N)- leave_comment
leave_comment -(1,1)- Comment

Comment -(0,N)- reply_to
reply_to -(0,1)- Comment

@endchen
```