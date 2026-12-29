# Descriptions

A driver operates at most one vehicle, and a vehicle is operated by at most one driver. Drivers have driver license, name (which comprises first name and last name), and vehicles have license plate number, VIN, year, colour, make and model. Note that VIN stands for vehicle identification number and this is unique for each vehicle. Assume that each driver must be assigned to a vehicle.

# Reference solution

```uml
@startchen

entity Driver {
  Name {
    First
    Last
  }
  DriversLicense <<key>>
}

entity Vehicle {
  VIN <<key>>
  LicenseNumber <<key>>
  Year
  Make
  Colour
  Model
}

relationship operates {
}

Driver -(1,1)- operates
operates -(0,1)- Vehicle

@endchen
```
