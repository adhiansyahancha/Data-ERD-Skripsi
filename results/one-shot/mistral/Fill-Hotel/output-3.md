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

@endchen
```

In this diagram, we have three entities: Hotel, Room, and Guest. The Hotel entity has a key attribute named Name. The Room entity has a key attribute named RoomNumber. The Guest entity has a key attribute named ID.

We have three relationships: is_part_of, stays_in, and is_booked_by. The is_part_of relationship connects a Hotel to one or more Rooms, indicating that each room is part of exactly one hotel. The stays_in relationship connects a Guest to one or more Rooms, indicating that a guest may stay in a hotel and book one or several rooms. The is_booked_by relationship connects a Room to none or more Guests, indicating that a room may be booked by none or more guests.
