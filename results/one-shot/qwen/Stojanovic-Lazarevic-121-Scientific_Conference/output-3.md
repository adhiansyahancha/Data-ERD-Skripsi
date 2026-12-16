```uml
@startchen

entity Conference {
  ConferenceID <<key>>
  Title
  NumberOfSessions (5,50)
}

entity Session {
  SessionID <<key>>
  Title
  StartTime
  ProgramPlace
  Room
  NumberOfSpeakers (1,3)
}

entity Room {
  RoomID <<key>>
  Size
}

entity Speaker {
  SpeakerID <<key>>
  FirstName
  LastName
  Sessions (0,4)
}

entity Participant {
  ParticipantID <<key>>
  Name
  Sessions (0,10)
}

entity Sponsor {
  SponsorID <<key>>
  Name
  NumberOfSponsors (0,20)
}

relationship assigned_to {
  RoomID
  SessionID
}

relationship presented_by {
  SpeakerID
  SessionID
}

relationship registered_for {
  ParticipantID
  SessionID
}

relationship supported_by {
  SponsorID
  ConferenceID
}

Conference -(1,1)- assigned_to
Session -(1,1)- presented_by
Session -(1,1)- registered_for
Session -(1,1)- supported_by

Room -(0,8)- assigned_to
Speaker -(0,4)- presented_by
Participant -(0,10)- registered_for
Sponsor -(0,20)- supported_by

@endchen
```