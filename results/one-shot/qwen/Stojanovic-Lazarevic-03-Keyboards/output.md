```uml
@startchen

entity KeyboardModel {
  ModelName
  InternalCode
  ReleaseYear <<key>>
}

entity SizeDescription {
  Label
  KeyCountRange
  LayoutStyle
}

entity Switch {
  SwitchName
  ActuationForce
  TactileBehavior
}

relationship equipped_with {
}

relationship described_by {
}

KeyboardModel -(0,1)- equipped_with
equipped_with -(1,1)- Switch

KeyboardModel -(0,N)- described_by
described_by -(0,N)- SizeDescription

@endchen
```