Here is the ER diagram for the given requirements:

```uml
@startchen

entity Department {
  Name <<key>>
  Phone <<multi>>
  Manager {
    EmployeeID <<key>>
    StartDate
  }
}

entity Project {
  Name
  Duedate
  Location
}

entity Supplier {
  ID <<key>>
  Name
  Specialty
}

entity Part {
  No
  Name
}

relationship supplies {
  Price
}

relationship controls {
}

Department -(1,1)- controls
controls -(0,N)- Project

Project -(0,N)- supplies
supplies -(1,N)- Part

Project -(0,N)- controls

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
  Supervisor {
    EmployeeID
  }
  DepartmentID
}

relationship works_on {
  HoursPerWeek
}

Employee -(0,N)- works_on
works_on -(0,N)- Project

entity Child {
  Name
  Sex
  Age
  RelationshipToEmployee
}

Employee -(1,N)- has_child

@endchen
```

This ER diagram represents the given requirements, including entities, attributes, relationships, and cardinalities. The diagram shows that a department has one manager, and each department controls multiple projects. Each project may have multiple parts supplied by various suppliers, and each project is controlled by only one department. Employees work for one department and may work on several projects, with the number of hours per week specified for each project. Employees may have multiple children, and each employee has a direct supervisor. The diagram also includes attributes for each entity as specified in the requirements.