```uml
@startchen

entity Employee {
  ID <<key>>
  Name
}

entity Project {
  ProjectName
  StartDate
  EndDate
  Budget
}

relationship leads {
}

Employee -(0,N)- leads
leads -(1,1)- Project

@endchen
```