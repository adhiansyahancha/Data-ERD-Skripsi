```uml
@startchen

entity Driver {
  DriverLicense <<key>>
  FirstName
  LastName
}

entity Vehicle {
  LicensePlateNumber <<key>>
  VIN <<key>>
  Year
  Colour
  Make
  Model
}

relationship operates {
  DriverLicense
}

Driver -(1,1)- operates
operates -(1,1)- Vehicle

@endchen
```