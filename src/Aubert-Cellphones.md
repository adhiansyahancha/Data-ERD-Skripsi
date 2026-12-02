# Teks deskripsi

A sim card have a format (mini-SIM, micro-SIM, etc.) and unique ICCID and IMSI numbers. A cellular network have an ITU region and a frequency band. A phone has one or two IMEI number, can connect to one or multiple cellular networks, and can hold zero, one or two sim cards. A contact (which is made of a name, a phone number and an email) can be stored either in the sim card or in the phone (in which case you can add a picture to the contact). Every phone must have at least one operating system installed on it, and an operating system has a name, a version and licence. Finally, an application (which is made of a name, a version number and a url) may or may not be compatible with a phone / operating system pair.

# ERD Acuan
Salah satu jawaban "yang mungkin"
```uml
@startchen

entity Contact {
  ID <<key>>
  Email
  PhoneNumber
  Name
}
entity SIMCard {
  ICCID <<key>>
  Format
  IMSI
}
entity Phone {
  ID <<key>>
  IMEI <<multi>>
}
entity CellularNetwork {
  ID <<key>>
  Band
  ITURegion
}
entity OS {
  ID <<key>>
  Name
  Licence
  Version
}
entity Application {
  ID <<key>>
  Name
  URL
  Version
}

relationship "stored_in" as stored_in_simcard {
}
relationship "stored_in" as stored_in_phone {
  Picture
}
relationship held_by {
}
relationship accessible_to {
}
relationship uses {
}
relationship is_compatible_with {
}

Contact -M- stored_in_simcard
stored_in_simcard -1- SIMCard

Contact -M- stored_in_phone
stored_in_phone -1- Phone

SIMCard -M- held_by
held_by -1- Phone

CellularNetwork -N- accessible_to
accessible_to =N= Phone

Phone =N= uses
uses -N- OS

Phone -N- is_compatible_with
is_compatible_with -N- OS
is_compatible_with -N- Application

@endchen
```

# Lisensi

[Clément Aubert dari School of Computer and Cyber Sciences, Augusta University](https://web.archive.org/web/20251112200039/https://spots.augusta.edu/caubert/db/ln/CSCI_3410_lecture_notes.pdf) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)

# Catatan
Konteks tambahan dari pengarang asli:
* Note that we sometimes introduced ID attributes, but could have done without as well (typically, by taking the name and version attributes and gathering them in the same attribute that could be used as a key, for the OS and APPLICATION entities).
* POSSESS is total on the COPY side because the statement reads “A copy of a document always ‘belongs’ to a particular library.”
* HOLD_BY could be 𝑁 ∶ 𝑀, since nothing in the statement says that a document can be put on hold by only one patron.
