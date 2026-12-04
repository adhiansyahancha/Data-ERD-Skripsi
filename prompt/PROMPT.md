Assume the following for the writing of ER diagrams:

Write rule 1: An ER diagram must be opened with `@startchen` and closed with `@endchen`.

```uml
@startchen
...
@endchen
```

Write rule 2: An entity must be written with `entity NAME` followed with curly braces. The braces must be opened as block (newline). Entity names are capitalised as PascalCase.

```uml
entity Customer {
}
```

Write rule 3: An attribute must be written inside entity block and intended by two spaces. Attributes can be written inside an attribute block. An attribute can be keys (`<<key>>`), derived (`<<derived>>`), or multivalued (`<<multi>>`), but they cannot be written without its attributes first.

```uml
entity Customer {
  ID <<key>>
  Name {
    First
    Last
  }
}
```

Write rule 4: A relationship must be written with `relationship NAME` followed with curly braces. The braces must be opened as block (newline). Relationship names are not capitalised. Attributes can be written inside relationship.

```uml
relationship rent {
  Date
}
```

Write rule 5: Entites can be connected with other entites by writing its structural constraint (cardinalities). Cardinalities must be written with min-max notation. Use "Look Here" convention when writing cardinalities. The convention is explained after the writing rules.

```uml
Customer -(0,N)- rent
rent -(0,1)- Movie
```

Write rule 6: A weak entity can be denoted with ``<<weak>>`` and an identifying relatiosnhip can be denoted with ``<<identifying>>``, but they must be written after the name and before the braces.

```uml
entity Entity1 <<weak>> {
}

relationship relation1 <<identifying>> {
}
```

Write rule 7: Entities and relationships can be given aliases.

```uml
entity "Customer" as CUSTOMER {
}

relationship "can rent" as RENT {
}

CUSTOMER -(0,N)- RENT
RENT -(0,1)- MOVIE
```

---

Here is an example of an ERD, which expresses that Persons own no or several cars and that cars may be parked in one garage. Further that cars always have to be owned by at least one person:

```uml
@startchen

entity Person {
  Name
}
entity Car {
  NumberPlate
}
entity Garage {
  GarageNo
}

relationship owns {
}
relationship parked_in {
}

Person -(0,N)- owns
owns -(1,N)- Car

Car -(0,1)- parked_in
parked_in -(0,N)- Garage

@endchen
```
The example uses Look Here convention, where (for instance) Persons own no or several cars is specified by placing `-(0,N)-` across the relationship owns from Person entity.

Create a new ER diagram using this syntax for the following scenario and do not add any information that is not described here and do not add any explanations:
