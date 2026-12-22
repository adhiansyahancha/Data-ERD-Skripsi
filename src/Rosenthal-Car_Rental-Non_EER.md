# Descriptions

The current fleet of the car rental consists of cars, with a unique vehicle number recorded for each car. To determine the usage period of a car, the acquisition date is recorded for each car. Moreover, the acquisition price is also recorded for each car as well as the color. In addition, each car is described by a car type designation and its range. The car rental has several different locations (e.g., in different towns). Cars can be rented at exactly one of the rental locations. A name is assigned to each location. Employees of the car rental are assigned to exactly one rental location. At least one employee works at each location. All employees of the car rental company are assigned an alphanumeric personnel number, and their first name and last name, date of birth and hire date are recorded. An employee may have one supervisor, can supervise any number of employees but not themselves. Customers of the car rental must be natural persons. When registering as customer, the first name, last name, date of birth as well as the date of registration are entered and a unique alphanumeric customer name is assigned. Customers of the car rental can rent any number of cars. A rental always refers to exactly one car. For a rental, the date of the rental and the due date are recorded in order to be able to determine if a car is overdue.

# Reference solution

```json
{
  "EntityTypes": [
    "Car, normal",
    "RentalLocation, normal",
    "Employee, normal",
    "Customer, normal",
    "Rental, normal"
  ],
  "RelationshipTypes": [
    "makes, normal",
    "refers_to, normal",
    "located_in, normal",
    "assigned_to, normal",
    "supervises, normal"
  ],
  "assign": [
    "Customer, makes, (0,N)",
    "Rental, makes, (1,1)",
    "Rental, refers_to, (1,1)",
    "Car, refers_to, (0,N)",
    "Car, located_in, (1,1)",
    "RentalLocation, located_in, (0,N)",
    "Employee, assigned_to, (1,1)",
    "RentalLocation, assigned_to, (1,N)",
    "Employee, supervises, (0,N)",
    "Employee, supervises, (0,1)"
  ],
  "has_attribute": [
    "Car, VehicleNumber, normal",
    "Car, AcquisitionDate, normal",
    "Car, AcquisitionPrice, normal",
    "Car, Color, normal",
    "Car, TypeDesignation, normal",
    "Car, Range, normal",
    "RentalLocation, Name, normal",
    "Employee, PersonnelNumber, normal",
    "Employee, FirstName, normal",
    "Employee, LastName, normal",
    "Employee, DateOfBirth, normal",
    "Employee, HireDate, normal",
    "Customer, FirstName, normal",
    "Customer, LastName, normal",
    "Customer, DateOfBirth, normal",
    "Customer, RegistrationDate, normal",
    "Customer, CustomerName, normal",
    "Rental, RentDate, normal",
    "Rental, DueDate, normal"
  ]
}
```

# Editor's note

Terdapat bagian EER yang dihilangkan dalam pasangan data ini, khususnya bagian ini:
> Car rentals can be made by individual customers and corporate customers. Customers of the car rental must be natural persons. When registering as customer, the first name, last name, date of birth as well as the date of regis- tration are entered and a unique alphanumeric customer name is assigned. For individual customers, the Interna- tional Bank Account Number (IBAN) for delayed returns of cars is recorded, which is not considered necessary for corporate customers. For corporate customers, the name of their organization is recorded.

Selain itu, diagram aslinya menggunakan pembacaan kardinalitas _Look Across_. Penulisan ulang di sini menggunakan _Look Here_.

# Usage terms
[Kristina Rosenthal, Stefan Strecker, and Monique Snoeck](https://doi.org/10.1007/s10270-022-01051-8) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
