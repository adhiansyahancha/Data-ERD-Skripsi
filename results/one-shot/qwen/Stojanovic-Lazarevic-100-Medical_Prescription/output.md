```uml
@startchen

entity Patient {
  FirstName
  LastName
  Address
  DateOfBirth <<key>>
}

entity Doctor {
  FirstName
  LastName
  Specialization
}

entity MedicineDrug {
  DrugID <<key>>
  DrugName
  AdverseEffects
  Description
}

entity Prescription {
  PrescriptionDate
}

relationship receives {
}

relationship includes {
  Dose
  Frequency
  Duration
}

Patient -(0,1)- receives
receives -(1,N)- Prescription

Prescription -(0,N)- includes
includes -(0,N)- MedicineDrug

MedicineDrug -(0,N)- includes
includes -(1,N)- Prescription

@endchen
```