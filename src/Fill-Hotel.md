# Descriptions

Hotels have at least one or several rooms and each room is in turn part of exactly one hotel. Each room has a room number. Guests may stay in a hotel and book one or several rooms. A room may in turn be booked by none or more guests.

# Reference solution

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
relationship books {
}

Hotel -(1,N)- has
has -(1,1)- Room

Guest -(0,N)- books
books -(0,N)- Room

@endchen
```

# Usage terms

[Hans-Georg Fill, Peter Fettkeb, and Julius Köpke](https://emisa-journal.org/emisa/article/view/318) granted them under [Creative Commons Attribution-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-sa/4.0/ )
