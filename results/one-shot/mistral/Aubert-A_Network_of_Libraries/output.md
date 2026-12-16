Here is the ER diagram for the given requirements in plain-text syntax:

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
  Document
  Library
}

entity Patron {
  LibraryCardNumber <<key>>
  Name
  Email
}

relationship belongs_to {
}
relationship reserves {
  ReservationDate
  ReturnDate
}
relationship borrows {
  BorrowDate
  ReturnDate
}

Copy -(0,N)- belongs_to
belongs_to -(1,N)- Library

Document -(0,N)- belongs_to

Patron -(0,N)- reserves
reserves -(0,N)- Copy

Patron -(0,N)- borrows
borrows -(0,N)- Copy

@endchen
```

In this ER diagram, we have three entities: Library, Document, and Patron. The Library entity has an address made up of number, street, and zip attributes. The Document entity has a kind, title, and catalog number attributes. The Copy entity represents a specific copy of a document, with a unique code and belonging to a particular library.

The Patron entity has a library card number, name, and email attributes. The relationships between entities are defined as follows:

- A copy belongs to one library (1,N)
- A library can have multiple copies (0,N)
- A document can have multiple copies (0,N)
- A copy can be reserved by zero or more patrons (0,N)
- A patron can reserve zero or more copies (0,N)
- A copy can be borrowed by one patron at a time (1,1)
- A patron can borrow zero or more copies (0,N)

The `reserves` and `borrows` relationships have associated attributes: ReservationDate, ReturnDate, BorrowDate, and ReturnDate.