```uml
@startchen

entity Hotel {
}

entity Room {
  RoomNumber
}

entity Guest {
}

relationship has {
}

relationship stay_in {
}

relationship book {
}

Hotel -(1,N)- has
has -(1,1)- Room

Guest -(0,N)- stay_in
stay_in -(0,1)- Hotel

Guest -(0,N)- book
book -(0,N)- Room

@endchen
```