```uml
@startchen

entity SimCard {
  Format
  ICCID <<key>>
  IMSI <<key>>
}

entity CellularNetwork {
  ITU_Region
  Frequency_Band
}

entity Phone {
  IMEI {
    Number1
    Number2
  }
}

entity Contact {
  Name
  Phone_Number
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
  Version_Number
  URL
}

relationship has_format {
}

relationship connect_to {
}

relationship hold {
}

relationship stored_in {
}

relationship installed_on {
}

relationship compatible_with {
}

SimCard -(1,1)- has_format
CellularNetwork -(1,1)- connect_to
Phone -(1,N)- connect_to
Phone -(0,2)- hold
hold -(1,1)- SimCard

Contact -(0,1)- stored_in
stored_in -(1,1)- SimCard
Contact -(0,1)- stored_in
stored_in -(1,1)- Phone

Phone -(1,N)- installed_on
installed_on -(1,1)- OperatingSystem

Application -(0,N)- compatible_with
compatible_with -(0,1)- Phone
compatible_with -(0,1)- OperatingSystem

@endchen
```