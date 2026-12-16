```uml
@startchen

entity SIMCard {
  Format
  ICCID <<key>>
  IMSI <<key>>
}

entity CellularNetwork {
  ITURegion <<key>>
  FrequencyBand <<key>>
}

entity Phone {
  IMEI <<multi>>
}

entity Contact {
  Name
  PhoneNumber
  Email
  Picture
}

entity OperatingSystem {
  Name
  Version
  License
}

entity Application {
  Name
  VersionNumber
  URL
}

relationship connects_to {
  Network
}

Phone -(0,2)- connects_to
connects_to -(1,N)- CellularNetwork

Phone -(0,2)- holds
holds -(0,2)- SIMCard

SIMCard -(0,1)- stores
stores -(0,1)- Contact

Phone -(1,N)- has
has -(1,1)- OperatingSystem

relationship compatible_with {
  OS
  Phone
}

compatible_with -(0,1)- Application

@endchen
```