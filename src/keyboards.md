# Descriptions

A keyboard model is described by a model name, internal code, and release year. Keyboard models vary in size, reflecting different layouts and intended use. A size description includes a label and general characteristics such as key count range and layout style. Keyboard models are equipped with one type of switches that define typing feel and sound. A switch is described by its name, actuation force, and tactile behavior. Additional characteristics such as case material, mounting style, and sound profile may be documented to further describe a keyboard model.

# Reference solution

```uml
@startchen

entity KeyboardModel {
  InternalCode <<key>>
  Name
  Year
  CaseMaterial
  MountingStyle
  SoundProfile
}
entity Size {
  Label
  Layout
  KeyCountRange
  IntendedUse
}
entity Switch {
  Name
  ActuationForce
  TactileBehavior
}

relationship have {
}
relationship use {
}

KeyboardModel -(1,1)- have
have -(0,N)- Size

KeyboardModel -(1,1)- use
use -(0,N)- Switch

@endchen
```
