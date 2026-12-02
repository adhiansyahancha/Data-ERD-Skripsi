```uml
@startchen

entity Hotel {
}
entity Room {
  RoomNumber
}
entity Guest {
}

relationship part_of {
}
relationship booked_by {
}

Hotel -(1,N)- part_of
part_of -(1,1)- Room

Guest -(0,N)- booked_by
booked_by -(0,N)- Room

@endchen
```
