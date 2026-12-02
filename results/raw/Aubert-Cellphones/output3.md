```uml
@startchen

entity SimCard {
  Format
  ICCID
  IMSI
}

entity CellularNetwork {
  ITU_Region
  FrequencyBand
}

entity Phone {
  IMEI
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
  Licence
}

entity Application {
  Name
  VersionNumber
  URL
}

relationship has_format {
}

SimCard -(1,1)- has_format
has_format -(0,N)- Format

relationship connects_to {
}

Phone -(1,N)- connects_to
connects_to -(1,N)- CellularNetwork

relationship holds {
}

Phone -(0,2)- holds
holds -(1,1)- SimCard

relationship stored_in {
}

Contact -(0,1)- stored_in
stored_in -(0,1)- SimCard

Contact -(0,1)- stored_in
stored_in -(0,1)- Phone

relationship installed_on {
}

OperatingSystem -(1,N)- installed_on
installed_on -(1,1)- Phone

relationship compatible_with {
}

Application -(0,N)- compatible_with
compatible_with -(0,N)- Phone
compatible_with -(0,N)- OperatingSystem

@endchen
```
