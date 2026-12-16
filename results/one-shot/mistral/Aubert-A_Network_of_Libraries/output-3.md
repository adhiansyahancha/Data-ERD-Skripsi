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
  Library <<identifying>>
}

entity Patron {
  LibraryCardNumber <<key>>
  Name
  Email
}

relationship borrows {
  BorrowDate
  ReturnDate
}

relationship reserves {
  ReserveDate
  ExpirationDate
}

Library -(1,N)- has_copies
has_copies -(0,N)- Copy

Copy -(1,N)- borrowed_by
borrowed_by -(0,1)- borrows

Copy -(0,1)- reserved_by
reserved_by -(0,N)- reserves

@endchen
```

In this ER diagram, I have defined four entities: Library, Document, Copy, and Patron. The Library entity has attributes Name and Address, which is a composite attribute made up of Number, Street, and Zip. The Document entity has attributes Kind, Title, and CatalogNumber, which is designated as a key. The Copy entity has attributes Code, which is designated as a key, Document, and Library, which is an identifying relationship. The Patron entity has attributes LibraryCardNumber, Name, and Email.

I have also defined two relationships: borrowed_by and reserved_by. The borrowed_by relationship has attributes BorrowDate and ReturnDate, while the reserved_by relationship has attributes ReserveDate and ExpirationDate. The cardinalities are defined as follows:

- A library can have multiple copies (0..N), and each copy belongs to one library.
- A copy can be borrowed by one patron (0..1) and can be reserved by multiple patrons (0..N).
- A patron can borrow multiple copies (0..N) and can reserve multiple copies (0..N).
- A copy can be borrowed while being reserved for one patron (0..1).