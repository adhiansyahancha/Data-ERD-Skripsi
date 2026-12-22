# Descriptions

Each patient has a first name, last name, address, and date of birth. Each doctor has a first name, last name, and specialization. Each medicine drug has an id, name, adverse effects, and description. Each prescription has a date. A patient receives prescriptions issued by a doctor. A prescription may include multiple medicine drugs. For each medicine drug included in a prescription, the prescription records the prescribed dose, frequency, and duration. The same medicine drug may appear in different prescriptions with different prescribed values.

# Reference solution

```uml
@startchen

entity MedicineDrug {
  ID <<key>>
  Name
  AdverseEffect
  Description
}
entity Prescription {
  Date
}
entity Includes {
  Dose
  Frequency
  Duration
}
entity Patient {
  FirstName
  LastName
  Address
  DateOfBirth
}
entity Doctor {
  FirstName
  LastName
  Specialization
}

relationship receive {
}
relationship issue {
}
relationship contain <<identifying>> {
}
relationship reference {
}

Patient -(0,N)- receive
receive -(1,1)- Prescription

Doctor -(0,N)- issue
issue -(1,1)- Prescription

Prescription -(0,N)- contain
contain -(1,1)- Includes

Includes -(1,1)- reference
reference -(0,N)- MedicineDrug

@endchen
```

# Editor's note

Kasus ini terdapat di dua korpus dari pengarang yang sama, yaitu TEXTER dan [sebuah korpus yang terdiri dari 36 deskripsi](https://zenodo.org/records/23089130) (dinamakan "Stojanovic-Lazarevic" di sini).

# Usage terms

[Tatjana Stojanović and Sasa Lazarevic](https://doi.org/10.5281/zenodo.20497271) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
