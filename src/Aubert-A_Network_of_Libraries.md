# Descriptions

You are asked to design a database for a network of libraries. Each library has a name, an address (made of a number, a street, and a zip), and have copies of documents available to borrow and to reserve. A document is of a particular kind (book, video, or disk), has a title, and an internal catalog number (that can be the ISBN, a barcode, etc.). There can be multiple copies of a document in the network, and each copy has a particular unique code. A copy of a document always “belongs” to a particular library, even when it is checked out. Furthermore, you want to be able to add the patrons in your database. A patron has a name, a unique library card number, and an email. A patron can reserve (put a hold on) multiple copies of documents for up to two weeks, and can borrow multiple copies of documents for one week if it is a video or a disk, and one month if it is a book. Of course, a copy can be borrowed by only one patron, but it can be put on hold for one patron while being borrowed.

# Reference solution

```json
{
  "EntityTypes": [
    "Library, normal",
    "Copy, normal",
    "Document, normal",
    "Patron, normal"
  ],
  "RelationshipTypes": [
    "possesses, normal",
    "borrowed_by, normal",
    "of, normal",
    "hold_by, normal"
  ],
  "assign": [
    "Library, possesses, (0,N)",
    "possesses, Copy, (1,1)",
    "Copy, of, (1,1)",
    "of, Document, (0,N)",
    "Copy, borrowed_by, (0,1)",
    "borrowed_by, Patron, (0,N)",
    "Copy, hold_by, (0,N)",
    "hold_by, Patron, (0,N)"
  ],
  "has_attribute": [
    "Library, Name, key",
    "Library, Address, composite",
    "Library, Address->Number, normal",
    "Library, Address->Street, normal",
    "Library, Address->Zip, normal",
    "Copy, Code, key",
    "Document, Kind, normal",
    "Document, Title, normal",
    "Document, CatalogNumber, key",
    "Patron, Email, normal",
    "Patron, Name, normal",
    "Patron, CardNumber, key",
    "borrowed_by, ReturnDate, normal",
    "hold_by, ExpirationDate, normal"
  ]
}
```

# Catatan

* We want to represent the fact that a single document can have multiple copies, which suggests that DOCUMENT and COPY are two separate entities.
* COPY could be made into a weak entity, OF being the identifying relation.
* Nothing in the statement forces a relationship between the patron and the library to exist, so, by simplicity, we do not add it. However, adding it would not have been a mistake.
* The fact that a COPY has to be of a particular kind does not force the kind attribute to be multi-valued or composite: it just means that if we were representing the domains as well, this attribute would have a particular domain that restricts the values to three possibilities (book, video or disk).
* POSSESS is total on the COPY side because the statement reads “A copy of a document always ‘belongs’ to a particular library.”
* HOLD_BY could be 𝑁 ∶ 𝑀, since nothing in the statement says that a document can be put on hold by only one patron.

# Editor's note

Diagram aslinya menggunakan notasi Elmasri dan Navathe, yang menggunakan _Look Across_ untuk pembacaan kardinalitas tetapi _Look Here_ untuk pembacaan partisipasi. Penulisan ulang disini diseragamkan menggunakan _Look Here_.

# Usage terms

[Clément Aubert from School of Computer and Cyber Sciences, Augusta University](https://web.archive.org/web/20251112200039/https://spots.augusta.edu/caubert/db/ln/CSCI_3410_lecture_notes.pdf) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
