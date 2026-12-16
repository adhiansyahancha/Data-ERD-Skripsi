Here is the ER diagram based on the provided description:

```uml
@startchen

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
entity MedicineDrug {
  ID <<key>>
  Name
  AdverseEffects
  Description
}
entity Prescription {
  Date <<derived>>
}

relationship receives {
  PrescribedDose
  Frequency
  Duration
}

Prescription -(0,N)- receives
receives -(0,N)- MedicineDrug
MedicineDrug -(0,N)- receives

@endchen
```

In this ER diagram, we have four entities: Patient, Doctor, MedicineDrug, and Prescription. The Patient entity has four attributes: FirstName, LastName, Address, and DateOfBirth. The Doctor entity has three attributes: FirstName, LastName, and Specialization. The MedicineDrug entity has four attributes: ID, Name, AdverseEffects, and Description. The Prescription entity has one attribute: Date (derived).

We also have one relationship, receives, which connects the Prescription and MedicineDrug entities. Each prescription can have multiple medicine drugs, and each medicine drug can appear in different prescriptions. For each medicine drug included in a prescription, the prescription records the prescribed dose, frequency, and duration. The relationship "receives" has three attributes: PrescribedDose, Frequency, and Duration.