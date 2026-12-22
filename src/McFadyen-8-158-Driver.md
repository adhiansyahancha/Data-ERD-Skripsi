# Descriptions

A driver operates at most one vehicle, and a vehicle is operated by at most one driver. Drivers have driver license, name (which comprises first name and last name), and vehicles have license plate number, VIN, year, colour, make and model. Note that VIN stands for vehicle identification number and this is unique for each vehicle. Assume that each driver must be assigned to a vehicle.

# Reference solution

```json
{
  "EntityTypes": [
    "Driver, normal",
    "Vehicle, normal"
  ],
  "RelationshipTypes": [
    "operates, normal"
  ],
  "assign": [
    "Driver, operates, (1,1)",
    "Vehicle, operates, (0,1)"
  ],
  "has_attribute": [
    "Driver, Name, composite",
    "Driver, Name->First, normal",
    "Driver, Name->Last, normal",
    "Driver, DriversLicense, key",
    "Vehicle, VIN, key",
    "Vehicle, LicenseNumber, key",
    "Vehicle, Year, normal",
    "Vehicle, Make, normal",
    "Vehicle, Colour, normal",
    "Vehicle, Model, normal"
  ]
}
```

# Catatan
Diagram aslinya menggunakan notasi Elmasri dan Navathe, yang menggunakan _Look Across_ untuk pembacaan kardinalitas tetapi _Look Here_ untuk pembacaan partisipasi. Penulisan ulang disini diseragamnkan menggunakan _Look Here_.

Konteks verbatim:
> A driver must participate in the operates relationship. Operates is mandatory for a driver entity

# Usage terms

[Ron McFadyen dari Applied Computer Science Department, University of Winnipeg](https://www.acs.uwinnipeg.ca/rmcfadyen/CreativeCommons/) granted them under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
