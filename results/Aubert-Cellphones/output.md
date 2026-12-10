```uml
@startchen

entity SimCard {
  Format
  ICCID <<key>>
  IMSI <<key>>
}

entity CellularNetwork {
  ITU_Region
  FrequencyBand
}

entity Phone {
  IMEI {
    Number1
    Number2
  }
}

entity OperatingSystem {
  Name
  Version
  Licence
}

entity Contact {
  Name
  PhoneNumber
  Email
  Picture
}

entity Application {
  Name
  VersionNumber
  Url
}

relationship has_format {
}

relationship connects_to {
}

relationship holds {
}

relationship installed_on {
}

relationship stored_in_sim {
}

relationship stored_in_phone {
}

relationship compatible_with {
}

SimCard -(1,1)- has_format
Phone -(1,N)- connects_to
CellularNetwork -(1,N)- connects_to
Phone -(0,2)- holds
SimCard -(0,2)- holds
Phone -(1,N)- installed_on
OperatingSystem -(1,N)- installed_on
Contact -(0,1)- stored_in_sim
SimCard -(0,N)- stored_in_sim
Contact -(0,1)- stored_in_phone
Phone -(0,N)- stored_in_phone
Application -(0,N)- compatible_with
Phone -(0,N)- compatible_with
OperatingSystem -(0,N)- compatible_with

@endchen
```