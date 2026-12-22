# Descriptions

A discussion platform allows registered users to publish posts and leave comments. Each comment has a unique identifier, textual content, and publication time, and is written by one user under one post. A comment may be written as a direct reply to another comment. The comment being replied to is also a comment in the same discussion. A comment can receive any number of direct replies, while each reply refers to at most one parent comment. Comments posted directly under a post do not have a parent comment. Reply chains may contain several levels, but circular reply chains are not allowed.

# Reference solution

```json
{
  "EntityTypes": [
    "User, normal",
    "Post, normal",
    "Comment, normal"
  ],
  "RelationshipTypes": [
    "write, normal",
    "under, normal",
    "reply_to, normal",
    "publish, normal"
  ],
  "assign": [
    "User, write, (0,N)",
    "Comment, write, (1,1)",
    "Comment, under, (1,1)",
    "Post, under, (0,N)",
    "Comment, reply_to, (0,1)",
    "Comment, reply_to, (0,N)",
    "User, publish, (0,N)",
    "Post, publish, (1,1)"
  ],
  "has_attribute": [
    "Comment, Identifier, key",
    "Comment, Content, normal",
    "Comment, PublicationTime, normal"
  ]
}
```

# Usage terms

[Tatjana Stojanović and Sasa Lazarevic](https://doi.org/10.5281/zenodo.23089129) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
