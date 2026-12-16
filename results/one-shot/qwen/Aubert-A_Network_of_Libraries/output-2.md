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
  Kind {
    Book
    Video
    Disk
  }
  Title
  CatalogNumber
}

entity Copy {
  CopyCode
  BelongsTo {
    Library
  }
}

relationship belongs_to {
}

Library -(0,N)- owns
owns -(1,N)- Copy

entity Patron {
  Name
  LibraryCardNumber <<key>>
  Email
}

relationship reserves {
  HoldUntil
}

relationship borrows {
  BorrowUntil
}

Patron -(0,N)- reserves
reserves -(0,1)- Copy

Copy -(0,1)- borrows
borrows -(0,1)- Patron

Copy -(0,1)- holds
holds -(0,1)- Patron

@endchen
```