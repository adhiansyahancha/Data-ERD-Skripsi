```uml
@startchen

entity Hotel {
}
entity Room {
  RoomNumber
}
entity Guest {
}

relationship has_room {
}
relationship stay_in {
}
relationship book {
}

Hotel -(1,N)- has_room
has_room -(1,1)- Room

Guest -(0,N)- stay_in
stay_in -(0,N)- Hotel

Guest -(0,N)- book
book -(0,N)- Room
Room -(0,N)- book

@endchen
```