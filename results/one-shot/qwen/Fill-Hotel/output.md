```uml
@startchen

entity Hotel {
  HotelID <<key>>
}

entity Room {
  RoomNumber
  HotelID <<key>>
}

relationship part_of {
}

Hotel -(1,N)- part_of
part_of -(1,1)- Room

entity Guest {
  GuestID <<key>>
}

relationship stays_at {
  CheckInDate
  CheckOutDate
}

relationship books {
  BookingDate
}

Hotel -(0,N)- stays_at
stays_at -(0,N)- Guest

Room -(0,N)- books
books -(0,N)- Guest

@endchen
```