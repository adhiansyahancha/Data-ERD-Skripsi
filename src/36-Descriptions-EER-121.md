# Teks deskripsi

A scientific conference publishes a program containing between five and fifty sessions. Each session has a title, a scheduled starting time, and a place in the program of one conference. The venue provides rooms of different sizes. A session is shown in the program with one room, and the timetable does not place more than eight sessions in the same room during the conference. Some available rooms may remain unused. Speakers may contribute to several parts of the program, but no speaker is scheduled for more than four sessions. A session may be presented by a single speaker or organized as a panel of up to three speakers. Registered participants build personal schedules by selecting up to ten sessions. Selection is optional, and a session can begin with no advance registrations. Because of venue limitations, registration for a session closes after two hundred participants. Sponsors may support several conferences organized by the association. A conference can be held without sponsorship, but the organizers accept no more than twenty sponsors for one event.

# ERD Acuan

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

entity Venue {
}

entity Speaker {
}

entity Participant {
}

entity Sponsor {
}

relationship contain {
}

relationship shown_in {
}

relationship presented_by {
}

relationship select {
}

relationship support {
}

relationship provide {
}

Conference -(5,50)- contain
contain -(1,1)- Session

Room -(0,8)- shown_in
shown_in -(1,1)- Session

Session -(1,3)- presented_by
presented_by -(0,4)- Speaker

Participant -(0,10)- select
select -(0,200)- Session

Conference -(0,20)- support
support -(0,N)- Sponsor

Room -(1,1)- provide
provide -(1,N)- Venue
@endchen
```

# Lisensi

[Tatjana Stojanović dan Sasa Lazarevic](https://doi.org/10.5281/zenodo.23089129) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
