```uml
@startchen

entity Department {
  Name <<key>>
  Phone {
    Number
  }
}

entity Employee {
  SSN <<key>>
  Name
  Address {
    City
    Street
    Building
  }
  Salary
  Birthdate
}

entity Project {
  Name
  DueDate
  Location
}

entity Supplier {
  ID <<key>>
  Name
  Speciality
}

entity Part {
  No <<key>>
  Name
}

relationship manages {
  StartDate
}

relationship controls {
}

relationship supplies {
  Price
}

relationship works_for {
}

relationship works_on {
  HoursPerWeek
}

relationship supervises {
}

relationship has_children {
}

Department -(1,1)- manages
manages -(1,1)- Employee

Department -(1,N)- controls
controls -(1,N)- Project

Project -(0,N)- supplies
supplies -(1,N)- Supplier
supplies -(1,N)- Part

Employee -(1,1)- works_for
works_for -(1,1)- Department

Employee -(0,N)- works_on
works_on -(0,N)- Project

Employee -(0,1)- supervises
supervises -(0,N)- Employee

Employee -(0,N)- has_children
has_children -(1,1)- Child

entity Child {
  Name
  Sex
  Age
  Relationship
}

@endchen
```