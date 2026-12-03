```uml
@startchen

entity Hotel {
}
entity Room {
  RoomNumber
}
entity Guest {
}

relationship has_rooms {
}
relationship is_part_of {
}
relationship stays_in {
}
relationship booked_by {
}

Hotel -(1,N)- has_rooms
has_rooms -(1,1)- Room

Room -(0,1)- is_part_of
is_part_of -(1,1)- Hotel

Guest -(0,N)- stays_in
stays_in -(0,N)- Hotel

Room -(0,N)- booked_by
booked_by -(0,N)- Guest

@endchen
```
