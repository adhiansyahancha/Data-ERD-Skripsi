# Descriptions

Each patient has a first name, last name, address, and date of birth. Each doctor has a first name, last name, and specialization. Each medicine drug has an id, name, adverse effects, and description. Each prescription has a date. A patient receives prescriptions issued by a doctor. A prescription may include multiple medicine drugs. For each medicine drug included in a prescription, the prescription records the prescribed dose, frequency, and duration. The same medicine drug may appear in different prescriptions with different prescribed values.

# Reference solution

```json
{
  "EntityTypes": [
    "MedicineDrug, normal",
    "Prescription, normal",
    "Includes, normal",
    "Patient, normal",
    "Doctor, normal"
  ],
  "RelationshipTypes": [
    "receive, normal",
    "issue, normal",
    "contain, identifying",
    "reference, normal"
  ],
  "assign": [
    "Patient, receive, (0,N)",
    "Prescription, receive, (1,1)",
    "Doctor, issue, (0,N)",
    "Prescription, issue, (1,1)",
    "Prescription, contain, (0,N)",
    "Includes, contain, (1,1)",
    "Includes, reference, (1,1)",
    "MedicineDrug, reference, (0,N)"
  ],
  "has_attribute": [
    "MedicineDrug, ID, key",
    "MedicineDrug, Name, normal",
    "MedicineDrug, AdverseEffect, normal",
    "MedicineDrug, Description, normal",
    "Prescription, Date, normal",
    "Includes, Dose, normal",
    "Includes, Frequency, normal",
    "Includes, Duration, normal",
    "Patient, FirstName, normal",
    "Patient, LastName, normal",
    "Patient, Address, normal",
    "Patient, DateOfBirth, normal",
    "Doctor, FirstName, normal",
    "Doctor, LastName, normal",
    "Doctor, Specialization, normal"
  ]
}
```

# Editor's note

Kasus ini terdapat di dua korpus dari pengarang yang sama, yaitu TEXTER dan [sebuah korpus yang terdiri dari 36 deskripsi](https://zenodo.org/records/23089130) (dinamakan "Stojanovic-Lazarevic" di sini).

# Usage terms

[Tatjana Stojanović and Sasa Lazarevic](https://doi.org/10.5281/zenodo.20497271) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
