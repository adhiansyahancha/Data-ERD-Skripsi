
```uml
@startchen

entity Driver {
  License
  Name {
    First
    Last
  }
}

entity Vehicle {
  LicensePlate
  VIN <<key>>
  Year
  Colour
  Make
  Model
}

relationship operates {
}

Driver -(1,1)- operates
operates -(1,1)- Vehicle

@endchen
```
