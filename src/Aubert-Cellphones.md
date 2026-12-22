# Descriptions

A sim card have a format (mini-SIM, micro-SIM, etc.) and unique ICCID and IMSI numbers. A cellular network have an ITU region and a frequency band. A phone has one or two IMEI number, can connect to one or multiple cellular networks, and can hold zero, one or two sim cards. A contact (which is made of a name, a phone number and an email) can be stored either in the sim card or in the phone (in which case you can add a picture to the contact). Every phone must have at least one operating system installed on it, and an operating system has a name, a version and licence. Finally, an application (which is made of a name, a version number and a url) may or may not be compatible with a phone / operating system pair.

# Reference solution

```json
{
  "EntityTypes": [
    "Contact, normal",
    "SIMCard, normal",
    "Phone, normal",
    "CellularNetwork, normal",
    "OS, normal",
    "Application, normal"
  ],
  "RelationshipTypes": [
    "stored_in_simcard, normal",
    "stored_in_phone, normal",
    "held_by, normal",
    "accessible_to, normal",
    "uses, normal",
    "is_compatible_with, normal"
  ],
  "assign": [
    "Contact, stored_in_simcard, (0,1)",
    "SIMCard, stored_in_simcard, (0,N)",
    "Contact, stored_in_phone, (0,1)",
    "Phone, stored_in_phone, (0,N)",
    "SIMCard, held_by, (0,1)",
    "Phone, held_by, (0,N)",
    "CellularNetwork, accessible_to, (0,N)",
    "Phone, accessible_to, (1,N)",
    "Phone, uses, (1,N)",
    "OS, uses, (0,N)",
    "Phone, is_compatible_with, (0,N)",
    "OS, is_compatible_with, (0,N)",
    "Application, is_compatible_with, (0,N)"
  ],
  "has_attribute": [
    "Contact, ID, key",
    "Contact, Email, normal",
    "Contact, PhoneNumber, normal",
    "Contact, Name, normal",
    "SIMCard, ICCID, key",
    "SIMCard, Format, normal",
    "SIMCard, IMSI, normal",
    "Phone, ID, key",
    "Phone, IMEI, multi",
    "CellularNetwork, ID, key",
    "CellularNetwork, Band, normal",
    "CellularNetwork, ITURegion, normal",
    "OS, ID, key",
    "OS, Name, normal",
    "OS, Licence, normal",
    "OS, Version, normal",
    "Application, ID, key",
    "Application, Name, normal",
    "Application, URL, normal",
    "Application, Version, normal",
    "stored_in_phone, Picture, normal"
  ]
}
```

# Catatan

> Note that we sometimes introduced ID attributes, but could have done without as well (typically, by taking the name and version attributes and gathering them in the same attribute that could be used as a key, for the OS and APPLICATION entities)

# Editor's note

Diagram aslinya menggunakan notasi Elmasri dan Navathe, yang menggunakan _Look Across_ untuk pembacaan kardinalitas tetapi _Look Here_ untuk pembacaan partisipasi. Penulisan ulang disini diseragamkan menggunakan _Look Here_.

# Usage terms

[Clément Aubert dari School of Computer and Cyber Sciences, Augusta University](https://web.archive.org/web/20251112200039/https://spots.augusta.edu/caubert/db/ln/CSCI_3410_lecture_notes.pdf) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
