Here is the ER diagram for the given requirements:

```uml
@startchen

entity SimCard {
  Format <<multi>>
  ICCID <<key>>
  IMSI <<key>>
}

entity CellularNetwork {
  ITURegion
  FrequencyBand
}

entity Phone {
  IMEI1
  IMEI2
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
  Url
  Compatibility
}

relationship has_sim_card {
}
relationship connects_to {
}
relationship stores_contact {
}
relationship has_operating_system {
}
relationship is_compatible_with {
}

Phone -(1,2)- has_sim_card
has_sim_card -(0,2)- SimCard

Phone -(1,N)- connects_to
connects_to -(1,N)- CellularNetwork

Phone -(0,2)- stores_contact
stores_contact -(0,N)- Contact

Phone -(1,1)- has_operating_system
has_operating_system -(1,N)- OperatingSystem

Application -(0,N)- is_compatible_with
is_compatible_with -(0,N)- Phone_OperatingSystem

@endchen
```

In this ER diagram, I have created entities for SimCard, CellularNetwork, Phone, Contact, OperatingSystem, and Application. I have also defined relationships for has_sim_card, connects_to, stores_contact, has_operating_system, and is_compatible_with. The cardinalities have been defined according to the given requirements. The SimCard entity has the Format attribute marked as multi-valued, and the ICCID and IMSI attributes are designated as keys. The Phone entity has two IMEI attributes, and the Phone_OperatingSystem entity is a composite entity representing the relationship between Phone and OperatingSystem. The Application entity has the Compatibility attribute, which represents the compatibility of an application with a phone/operating system pair.