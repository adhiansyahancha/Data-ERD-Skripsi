```uml
@startchen

entity Department {
  DepartmentName <<key>>
  ManagerSSN <<key>>
  ManagerName
  ManagerStartDate
}

entity Employee {
  EmployeeSSN <<key>>
  Name
  Address {
    City
    Street
    Building
  }
  Salary
  Birthdate
  DirectSupervisorSSN
}

entity Project {
  ProjectName
  Duedate
}

entity Supplier {
  SupplierID <<key>>
  SupplierName
  Speciallity
}

entity Part {
  PartNo <<key>>
  PartName
}

entity DepartmentControlsProject {
  DepartmentName <<key>>
  ProjectName <<key>>
}

entity Supplies {
  SupplierID <<key>>
  PartNo <<key>>
  ProjectName <<key>>
  Price
}

entity WorksOn {
  EmployeeSSN <<key>>
  ProjectName <<key>>
  HoursPerWeek
}

entity Child {
  EmployeeSSN <<key>>
  ChildName
  Sex
  Age
  RelationshipToEmployee
}

relationship manages {
}

Department -(1,1)- manages
manages -(1,1)- Employee

relationship controls {
}

Department -(1,N)- controls
controls -(0,N)- Project

relationship works_on {
}

Employee -(1,N)- works_on
works_on -(0,N)- Project

relationship supplies {
}

Supplier -(0,N)- supplies
supplies -(0,N)- Part

relationship has {
}

Employee -(0,N)- has
has -(1,N)- Child

@endchen
```