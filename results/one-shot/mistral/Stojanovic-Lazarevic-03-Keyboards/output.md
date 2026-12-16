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

entity KeyboardModel_Size {
  Quantity
}

entity KeyboardModel_Switch {
  Quantity
}

entity Size_Characteristics {
  CharacteristicName
  CharacteristicValue
}

entity Switch_Characteristics {
  CharacteristicName
  CharacteristicValue
}

entity KeyboardModel {
  -(1,1)- KeyboardModel_Size
  -(1,N)- KeyboardModel_Switch
}

Size -(0,N)- KeyboardModel_Size
Switch -(0,N)- KeyboardModel_Switch

KeyboardModel -(0,N)- Size_Characteristics
Size_Characteristics -(0,N)- KeyboardModel

KeyboardModel -(0,N)- Switch_Characteristics
Switch_Characteristics -(0,N)- KeyboardModel

@endchen
```

In this ER diagram, we have the following entities:

1. KeyboardModel
2. Size
3. Switch

The relationships between these entities are:

1. KeyboardModel_Size (many-to-one)
2. KeyboardModel_Switch (many-to-one)
3. Size_Characteristics (many-to-many)
4. Switch_Characteristics (many-to-many)

The attributes for each entity are:

1. KeyboardModel: ModelName, InternalCode, ReleaseYear
2. Size: Label, KeyCountRange, LayoutStyle
3. Switch: Name, ActuationForce, TactileBehavior
4. KeyboardModel_Size: Quantity
5. KeyboardModel_Switch: Quantity
6. Size_Characteristics: CharacteristicName, CharacteristicValue
7. Switch_Characteristics: CharacteristicName, CharacteristicValue

The characteristics for each entity are optional and can be added as needed.