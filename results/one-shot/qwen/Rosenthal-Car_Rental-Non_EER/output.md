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

entity RentalLocation {
  Name <<key>>
}

entity Employee {
  PersonnelNumber <<key>>
  FirstName
  LastName
  DateOfBirth
  HireDate
  Supervisor <<weak>>
}

relationship assigned_to {
  EmployeeNumber
  Supervises
}

entity Customer {
  FirstName
  LastName
  DateOfBirth
  RegistrationDate
  CustomerName <<key>>
}

relationship rents {
  RentalDate
  DueDate
}

Car -(0,N)- assigned_to
assigned_to -(1,N)- RentalLocation

Employee -(1,N)- assigned_to
assigned_to -(1,N)- RentalLocation

Customer -(0,N)- rents
rents -(1,N)- Car

@endchen
```