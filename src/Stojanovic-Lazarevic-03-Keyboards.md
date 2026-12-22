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

# Editor's note

Kasus ini terdapat di dua korpus dari pengarang yang sama, yaitu TEXTER dan [sebuah korpus yang terdiri dari 36 deskripsi](https://zenodo.org/records/23089130) (dinamakan "Stojanovic-Lazarevic" di sini).

# Usage terms

[Tatjana Stojanović, Kristina Jovanović, Sasa Lazarevic](https://doi.org/10.5281/zenodo.20497271) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
