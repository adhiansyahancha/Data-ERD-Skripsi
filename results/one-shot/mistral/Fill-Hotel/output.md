Here is the ER diagram for the given requirements:

```uml
@startchen

entity Hotel {
  Name <<key>>
}
entity Room {
  RoomNumber
}
entity Guest {
  ID <<key>>
}

relationship is_part_of {
}
relationship stays_in {
}
relationship is_booked_by {
}

Hotel -(1,N)- is_part_of
is_part_of -(1,N)- Room

Room -(1,N)- is_booked_by
is_booked_by -(0,N)- Guest
is_booked_by -(0,1)- stays_in
stays_in -(0,N)- Hotel

@endchen
```

In this diagram, we have three entities: Hotel, Room, and Guest. The Hotel entity has a key attribute named Name. The Room entity has a key attribute named RoomNumber. The Guest entity has a key attribute named ID.

We have three relationships: is_part_of, stays_in, and is_booked_by. The is_part_of relationship represents the relationship between a Hotel and its Rooms. Each Hotel has one or more Rooms, and each Room is part of exactly one Hotel.

The stays_in relationship represents the relationship between a Guest and a Hotel. A Guest may stay in a Hotel and book one or several Rooms. A Hotel may have none or more Guests staying in it.

The is_booked_by relationship represents the relationship between a Room and its Guests. A Room may be booked by none or more Guests. A Guest may book none or several Rooms.