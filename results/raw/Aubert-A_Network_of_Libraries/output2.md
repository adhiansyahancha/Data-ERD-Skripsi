```uml
@startchen

entity Library {
  Name
  Number
  Street
  Zip
}

entity Document {
  Kind
  Title
  CatalogNumber
}

entity Copy {
  Code
}

entity Patron {
  Name
  LibraryCardNumber
  Email
}

relationship belongs_to {
}

relationship has_copies {
}

relationship reserves {
}

relationship borrows {
}

Library -(1,N)- belongs_to
belongs_to -(1,1)- Copy

Document -(1,N)- has_copies
has_copies -(1,1)- Copy

Patron -(0,N)- reserves
reserves -(0,N)- Copy

Patron -(0,N)- borrows
borrows -(0,1)- Copy

@endchen
```
