Here is the ER diagram for the given requirements:

```uml
@startchen

entity Employee {
  ID <<key>>
  Name
}

entity Project {
  ID <<key>>
  Name
  Start
  End
  Budget
}

relationship leads {
}

Employee -(0,N)- leads
leads -(1,1)- Project

@endchen
```

In this ER diagram, we have two entities: Employee and Project. Each employee has an ID and a name, while each project has an ID, a name, a start date, an end date, and a budget. The relationship `leads` connects an employee to a project, with the cardinality indicating that an employee can lead several projects (0 or more), but a project can only be led by exactly one employee (1 and only 1).