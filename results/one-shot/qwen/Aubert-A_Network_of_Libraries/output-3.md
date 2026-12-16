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
  LibraryCardNumber
  Email
}

relationship reserves {
  ReservationEndDate
}

relationship borrows {
  BorrowEndDate
}

Patron -(0,N)- reserves
reserves -(0,1)- Copy

Patron -(0,N)- borrows
borrows -(0,1)- Copy

@endchen
```