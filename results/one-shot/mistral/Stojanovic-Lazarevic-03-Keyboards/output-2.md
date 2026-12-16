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

entity KeyboardModel -(1,N)- KeyboardModel_Size
KeyboardModel_Size -(1,N)- Size
Size -(1,N)- Size_Characteristics

KeyboardModel -(1,N)- KeyboardModel_Switch
KeyboardModel_Switch -(1,N)- Switch
Switch -(0,N)- Switch_Characteristics

@endchen
```

In this ER diagram, we have the entities `KeyboardModel`, `Size`, and `Switch`. The `KeyboardModel` entity has attributes `ModelName`, `InternalCode`, and `ReleaseYear`. The `Size` entity has attributes `Label`, `KeyCountRange`, and `LayoutStyle`. The `Switch` entity has attributes `Name`, `ActuationForce`, and `TactileBehavior`.

The relationships between the entities are as follows:

- A `KeyboardModel` can have one or more `Size` descriptions and one or more `Switch` types.
- A `Size` description is associated with one `KeyboardModel` and can have one or more characteristics.
- A `Switch` can have one or more characteristics.
- A `KeyboardModel` is associated with a specific number (`Quantity`) of each `Size` and `Switch`.

The `Size_Characteristics` and `Switch_Characteristics` entities are used to store additional characteristics for `Size` and `Switch` entities, respectively.