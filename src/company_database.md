# Descriptions

The company is organized into departments. Each department has a unique name, phone (each department may has more than one phone number), and an employee who manages the department. We keep track of the start date of the department manager. Each department controls a number of projects. Each project has a name, Duedate to be finished. Projects may have same names but in different locations. There are suppliers that supply specific parts for each project. The price of each part supplied for specific project by specific supplier should be stored.  Each part has name and identified by its no.. Suppliers have Ids, names and speciallity.  We store each employee's social security number, name, address, salary, and birthdate. Employee address should specify city, street & building. Each employee works for one department but may work on several projects. We keep track of the number of hours per week that an employee currently works on each project. We also keep track of the direct supervisor of each employee. Each employee may have a number of children. For each child, we keep track of their name, sex, age, and relationship to employee.

# Reference solution

```uml
@startchen

entity Employee {
  Name
  SSN <<key>>
  Salary
  Address {
    City
    Street
    Building
  }
}
entity Department {
  Name
  Phone <<multi>>
  NumberOfEmployee <<derived>>
}
entity Project {
  Name <<key>>
  Location <<key>>
  DueTime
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
entity Child <<weak>> {
  Name
  Age
  Sex
}

relationship manage {
}
relationship works_at {
}
relationship execute {
}
relationship supervise {
}
relationship control {
}
relationship supply {
  Price
}
relationship has <<identifying>> {
}

Employee -(1,1)- manage
manage -(1,1)- Department

Employee -(1,1)- works_at
works_at -(0,N)- Department

Employee -(0,N)- execute
execute -(0,N)- Project

Employee -(0,1)- supervise
supervise -(0,N)- Employee

Department -(0,N)- control
control -(0,1)- Project

Supplier -(0,N)- supply
supply -(0,N)- Part
supply -(0,N)- Project

Employee -(1,N)- has
has -(1,1)- Child

@endchen
```
