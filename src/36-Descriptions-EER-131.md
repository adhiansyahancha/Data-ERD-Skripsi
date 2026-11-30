# Teks deskripsi

A discussion platform allows registered users to publish posts and leave comments. Each comment has a unique identifier, textual content, and publication time, and is written by one user under one post. A comment may be written as a direct reply to another comment. The comment being replied to is also a comment in the same discussion. A comment can receive any number of direct replies, while each reply refers to at most one parent comment. Comments posted directly under a post do not have a parent comment. Reply chains may contain several levels, but circular reply chains are not allowed.

# ERD Acuan

```uml
@startchen
left to right direction

entity User {
}
entity Post {
}
entity Comment {
Identifier <<key>>
Content
PublicationTime
}

relationship write {
}
relationship under {
}
relationship reply_to {
}
relationship publish {
}

Comment -(1,1)- write
write -(0,N)- User

Comment -(1,1)- under
under -(0,N)- Post

Comment -(0,1)- reply_to
reply_to -(0,N)- Comment

Post -(1,1)- publish
publish -(0,N)- User

@endchen
```

# Lisensi

[Tatjana Stojanović dan Sasa Lazarevic](https://doi.org/10.5281/zenodo.23089129) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
