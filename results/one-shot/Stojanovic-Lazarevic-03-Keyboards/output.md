```uml
@startchen

entity KeyboardModel {
  ModelName
  InternalCode
  ReleaseYear
  Size {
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

relationship equipped_with {
}

KeyboardModel -(1,N)- equipped_with
equipped_with -(1,1)- Switch

@endchen
```