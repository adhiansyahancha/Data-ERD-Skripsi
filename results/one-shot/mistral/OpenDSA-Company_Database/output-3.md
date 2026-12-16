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
supplies -(0,N)- Part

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
  DepartmentID <<key>>
  SupervisorID <<key>>
  Projects {
    ProjectID <<key>>
    HoursPerWeek
  }
  Children {
    ChildName
    Sex
    Age
    RelationshipToEmployee
  }
}

@endchen
```

This ER diagram represents the given requirements, including entities, attributes, relationships, and cardinalities. The diagram shows that a department has a unique name, phone, and a manager who manages the department. A department controls multiple projects, and each project has a name, due date, location, and is supplied by multiple parts.

Suppliers provide specific parts for each project at a certain price. Parts have a name and are identified by their number. Employees have a social security number, name, address, salary, birthdate, department, supervisor, and work on multiple projects with a specific number of hours per week. Each employee also has multiple children with their names, sex, age, and relationship to the employee.