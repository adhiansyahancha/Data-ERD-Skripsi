```uml
@startchen

entity Library {
  Name
  Address {
    Number
    Street
    Zip
  }
}

entity Document {
  Kind
  Title
  CatalogNumber <<key>>
}

entity Copy {
  Code <<key>>
}

entity Patron {
  Name
  LibraryCardNumber <<key>>
  Email
}

relationship belongs_to {
}

relationship reserve {
  Duration
}

relationship borrow {
  Duration
}

Library -(1,N)- belongs_to
belongs_to -(1,1)- Copy

Document -(1,N)- Copy

Patron -(0,N)- reserve
reserve -(0,N)- Copy

Patron -(0,1)- borrow
borrow -(0,1)- Copy

@endchen
```