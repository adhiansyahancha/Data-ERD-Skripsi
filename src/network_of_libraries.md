# Descriptions

You are asked to design a database for a network of libraries. Each library has a name, an address (made of a number, a street, and a zip), and have copies of documents available to borrow and to reserve. A document is of a particular kind (book, video, or disk), has a title, and an internal catalog number (that can be the ISBN, a barcode, etc.). There can be multiple copies of a document in the network, and each copy has a particular unique code. A copy of a document always “belongs” to a particular library, even when it is checked out. Furthermore, you want to be able to add the patrons in your database. A patron has a name, a unique library card number, and an email. A patron can reserve (put a hold on) multiple copies of documents for up to two weeks, and can borrow multiple copies of documents for one week if it is a video or a disk, and one month if it is a book. Of course, a copy can be borrowed by only one patron, but it can be put on hold for one patron while being borrowed.

# Reference solution

```uml
@startchen

entity Library {
  Name <<key>>
  Address {
    Number
    Street
    Zip
  }
}
entity Copy {
  Code <<key>>
}
entity Document {
  Kind
  Title
  CatalogNumber <<key>>
}
entity Patron {
  Email
  Name
  CardNumber <<key>>
}

relationship possesses {
}
relationship borrowed_by {
  ReturnDate
}
relationship of {
}
relationship hold_by {
  ExpirationDate
}

Library -(0, N)- possesses
possesses  -(1,1)- Copy

Copy -(1,1)- of
of -(0,N)- Document

Copy -(0,1)- borrowed_by
borrowed_by -(0,N)- Patron

Copy -(0,N)- hold_by
hold_by -(0,N)- Patron

@endchen
```
