# Descriptions

Hotels have at least one or several rooms and each room is in turn part of exactly one hotel. Each room has a room number. Guests may stay in a hotel and book one or several rooms. A room may in turn be booked by none or more guests.

# Reference solution

```json
{
  "EntityTypes": [
    "Hotel, normal",
    "Room, normal",
    "Guest, normal"
  ],
  "RelationshipTypes": [
    "has, normal",
    "books, normal"
  ],
  "assign": [
    "Hotel, has, (1,N)",
    "Room, has, (1,1)",
    "Guest, books, (0,N)",
    "Room, books, (0,N)"
  ],
  "has_attribute": [
    "Room, RoomNumber, normal"
  ]
}
```

# Usage terms

[Hans-Georg Fill, Peter Fettkeb, and Julius Köpke](https://emisa-journal.org/emisa/article/view/318) granted them under [Creative Commons Attribution-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-sa/4.0/ )
