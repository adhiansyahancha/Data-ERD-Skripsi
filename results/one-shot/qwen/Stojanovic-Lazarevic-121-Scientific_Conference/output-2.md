```uml
@startchen

entity Conference {
  Name <<key>>
  NumberOfSessions (5,50)
}

entity Session {
  Title
  StartTime
  ProgramPlace <<key>>
}

entity Room {
  RoomNumber
  Capacity
}

entity Speaker {
  Name
  NumberOfSessions (0,4)
}

entity Panel {
  Speaker1
  Speaker2 (optional)
  Speaker3 (optional)
}

entity Participant {
  ID <<key>>
  SelectedSessions (0,10)
}

entity Sponsor {
  Name
  NumberOfConferences (0,20)
}

relationship program {
  ProgramPlace
}

relationship uses {
  Room
}

relationship presents {
  Speaker
}

relationship organizes {
  Panel
}

relationship registers {
  Participant
}

relationship supports {
  Sponsor
}

Conference -(1,1)- program
Session -(1,1)- uses
Session -(1,1)- presents
Session -(0,3)- organizes
Participant -(0,N)- registers
Conference -(0,N)- supports

@endchen
```