# Descriptions

A scientific conference publishes a program containing between five and fifty sessions. Each session has a title, a scheduled starting time, and a place in the program of one conference. The venue provides rooms of different sizes. A session is shown in the program with one room, and the timetable does not place more than eight sessions in the same room during the conference. Some available rooms may remain unused. Speakers may contribute to several parts of the program, but no speaker is scheduled for more than four sessions. A session may be presented by a single speaker or organized as a panel of up to three speakers. Registered participants build personal schedules by selecting up to ten sessions. Selection is optional, and a session can begin with no advance registrations. Because of venue limitations, registration for a session closes after two hundred participants. Sponsors may support several conferences organized by the association. A conference can be held without sponsorship, but the organizers accept no more than twenty sponsors for one event.

# Reference solution

```json
{
  "EntityTypes": [
    "Conference, normal",
    "Session, normal",
    "Room, normal",
    "Venue, normal",
    "Speaker, normal",
    "Participant, normal",
    "Sponsor, normal"
  ],
  "RelationshipTypes": [
    "contain, normal",
    "shown_in, normal",
    "presented_by, normal",
    "select, normal",
    "support, normal",
    "provide, normal"
  ],
  "assign": [
    "Conference, contain, (5,50)",
    "Session, contain, (1,1)",
    "Room, shown_in, (0,8)",
    "Session, shown_in, (1,1)",
    "Session, presented_by, (1,3)",
    "Speaker, presented_by, (0,4)",
    "Participant, select, (0,10)",
    "Session, select, (0,200)",
    "Sponsor, support, (0,N)",
    "Conference, support, (0,20)",
    "Venue, provide, (1,N)",
    "Room, provide, (1,1)"
  ],
  "has_attribute": [
    "Session, Title, normal",
    "Session, StartTime, normal",
    "Room, Size, normal"
  ]
}
```

# Usage terms

[Tatjana Stojanović and Sasa Lazarevic](https://doi.org/10.5281/zenodo.23089129) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
