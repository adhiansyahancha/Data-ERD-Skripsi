```uml
@startchen

entity Car {
  VehicleNumber <<key>>
  AcquisitionDate
  AcquisitionPrice
  Color
  CarType
  Range
}

entity Location {
  Name
}

entity Employee {
  PersonnelNumber <<key>>
  FirstName
  LastName
  DateOfBirth
  HireDate
}

entity Customer {
  CustomerName <<key>>
  FirstName
  LastName
  DateOfBirth
  DateOfRegistration
}

relationship assigned_to {
}

relationship rents {
  Date
  DueDate
}

relationship supervises {
}

Car -(1,1)- assigned_to
assigned_to -(1,N)- Location

Employee -(1,1)- assigned_to
assigned_to -(1,N)- Employee

Employee -(0,1)- supervises
supervises -(0,N)- Employee

Customer -(0,N)- rents
rents -(1,1)- Car

@endchen
```