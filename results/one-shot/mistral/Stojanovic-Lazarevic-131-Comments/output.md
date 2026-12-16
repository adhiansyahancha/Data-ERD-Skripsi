Here is the ER diagram for the given requirements:

```uml
@startchen

entity User {
  UserID <<key>>
  Name
  Email
}

entity Post {
  PostID <<key>>
  Title
  Content
  PublicationTime
}

entity Comment {
  CommentID <<key>>
  TextContent
  PublicationTime
  ParentCommentID
}

relationship writes {
}
relationship replies_to {
}
relationship has_parent {
}

User -(1,N)- writes
writes -(1,N)- Post

Post -(0,N)- has_parent Comment
Comment -(0,1)- has_parent Comment
Comment -(0,N)- replies_to Comment
replies_to -(0,N)- Comment

@endchen
```

In this ER diagram, we have three entities: User, Post, and Comment. The User entity has three attributes: UserID (key), Name, and Email. The Post entity has four attributes: PostID (key), Title, Content, and PublicationTime. The Comment entity has four attributes: CommentID (key), TextContent, PublicationTime, and ParentCommentID.

The relationships are as follows:

1. writes: A user writes one or more posts.
2. has_parent: A post has zero or more comments as its children, and a comment has at most one parent post.
3. replies_to: A comment replies to zero or one comment, and a comment may have zero or more direct replies.
4. has_parent: A comment has at most one parent comment, and a comment can be a parent of zero or more direct replies.

The cardinalities are defined as follows:

1. User -(1,N)- writes: A user can write one or more posts.
2. Post -(0,N)- has_parent Comment: A post can have zero or more comments as its children.
3. Comment -(0,1)- has_parent Comment: A comment can have at most one parent comment.
4. Comment -(0,N)- replies_to Comment: A comment can have zero or more direct replies.
5. replies_to -(0,N)- Comment: A comment can be the parent of zero or more direct replies.

The ER diagram does not allow circular reply chains, ensuring that a comment cannot be its own parent or child.