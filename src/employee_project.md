# Descriptions

An employee has a name. A project has a name, a start, an end and a budget. An employee can lead several projects, but a project can only be led by exactly one employee.

# Reference solution

```uml
@startchen

entity Employee {
  Name
}
entity Project {
  Name
  Beginning
  End
  Budget
}

relationship leads {
}

Employee -(0,N)- leads
leads -(1,1)- Project

@endchen
```
