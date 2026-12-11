```uml
@startchen

entity KeyboardModel {
  ModelName
  InternalCode
  ReleaseYear
  SizeDescription {
    Label
    KeyCountRange
    LayoutStyle
  }
  CaseMaterial
  MountingStyle
  SoundProfile
}

entity Switch {
  Name
  ActuationForce
  TactileBehavior
}

relationship has_size {
}

relationship equipped_with {
}

KeyboardModel -(1,1)- has_size
has_size -(1,1)- SizeDescription

KeyboardModel -(1,N)- equipped_with
equipped_with -(1,1)- Switch

@endchen
```