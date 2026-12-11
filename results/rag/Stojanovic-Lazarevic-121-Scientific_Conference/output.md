```uml
@startchen

entity Conference {
}

entity Session {
  Title
  StartTime
}

entity Room {
  Size
}

entity Speaker {
}

entity Participant {
}

entity Sponsor {
}

relationship contains {
}

relationship held_in {
}

relationship contributes_to {
}

relationship presented_by {
}

relationship selects {
}

relationship supports {
}

Conference -(1,N)- contains
contains -(5,50)- Session

Session -(1,1)- held_in
held_in -(0,8)- Room

Speaker -(0,4)- contributes_to
contributes_to -(1,3)- Session

Participant -(0,10)- selects
selects -(0,200)- Session

Sponsor -(0,N)- supports
supports -(0,20)- Conference

@endchen
```