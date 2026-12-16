Here is the ER diagram for the given requirements:

```uml
@startchen

entity KeyboardModel {
  ModelName
  InternalCode <<key>>
  ReleaseYear
}

entity Size {
  Label
  KeyCountRange
  LayoutStyle
}

entity Switch {
  Name
  ActuationForce
  TactileBehavior
}

entity AdditionalCharacteristics {
  CaseMaterial
  MountingStyle
  SoundProfile
}

relationship has_size {
}
relationship uses_switch {
}
relationship has_additional_characteristics {
}

KeyboardModel -(1,N)- has_size
has_size -(1,N)- Size

KeyboardModel -(1,N)- uses_switch
uses_switch -(0,N)- Switch

KeyboardModel -(0,N)- has_additional_characteristics
has_additional_characteristics -(0,N)- AdditionalCharacteristics

@endchen
```

This ER diagram represents the relationships between KeyboardModel, Size, Switch, and AdditionalCharacteristics entities. The `has_size`, `uses_switch`, and `has_additional_characteristics` relationships are established between the KeyboardModel and their respective entities. The cardinalities are defined as follows:

- A KeyboardModel can have one or more sizes.
- A KeyboardModel can use one or more switches.
- A KeyboardModel can have zero or more additional characteristics.

The `Size`, `Switch`, and `AdditionalCharacteristics` entities are weak entities, as they are not independent and require a KeyboardModel to exist. The `has_size`, `uses_switch`, and `has_additional_characteristics` relationships are identifying relationships, as they help to uniquely identify a KeyboardModel.