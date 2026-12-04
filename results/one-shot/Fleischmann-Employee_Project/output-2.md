```uml
@startchen

entity Employee {
  Name
}

entity Project {
  Name
  Start
  End
  Budget
}

relationship leads {
}

Employee -(1,N)- leads
leads -(1,1)- Project

@endchen
```
