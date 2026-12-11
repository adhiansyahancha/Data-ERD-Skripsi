```uml
@startchen

entity Patient {
  Name {
    First
    Last
  }
  Address
  DateOfBirth
}

entity Doctor {
  Name {
    First
    Last
  }
  Specialization
}

entity MedicineDrug {
  ID <<key>>
  Name
  AdverseEffects
  Description
}

entity Prescription {
  Date
}

relationship receives {
}

relationship issued_by {
}

relationship includes {
  PrescribedDose
  Frequency
  Duration
}

Patient -(1,N)- receives
receives -(1,1)- Prescription

Prescription -(1,N)- issued_by
issued_by -(1,N)- Doctor

Prescription -(1,N)- includes
includes -(1,N)- MedicineDrug

@endchen
```