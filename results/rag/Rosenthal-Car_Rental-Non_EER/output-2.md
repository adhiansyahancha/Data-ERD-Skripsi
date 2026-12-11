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

relationship rented_at {
}

relationship assigned_to {
}

relationship supervises {
}

relationship rents {
}

relationship rental {
  Date
  DueDate
}

Car -(1,1)- rented_at
rented_at -(1,N)- Location

Employee -(1,1)- assigned_to
assigned_to -(1,N)- Location

Employee -(0,1)- supervises
supervises -(0,N)- Employee

Customer -(0,N)- rents
rents -(1,1)- Car

Car -(1,1)- rental
rental -(1,1)- Customer

@endchen
```