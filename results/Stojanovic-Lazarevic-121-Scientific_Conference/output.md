```uml
@startchen

entity Conference {
}

entity Program {
  Title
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

relationship publishes {
}

relationship has_session {
}

relationship located_in {
}

relationship contributes {
}

relationship presented_by {
}

relationship selects {
}

relationship supports {
}

Conference -(1,1)- publishes
publishes -(5,50)- has_session

has_session -(1,1)- Session
Session -(1,1)- located_in
located_in -(0,8)- Room

Speaker -(0,4)- contributes
contributes -(1,3)- Session

Participant -(0,10)- selects
selects -(0,200)- Session

Sponsor -(0,N)- supports
supports -(0,20)- Conference

@endchen
```