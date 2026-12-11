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

relationship lead {
}

Employee -(1,N)- lead
lead -(1,1)- Project

@endchen
```