# Teks deskripsi

A keyboard model is described by a model name, internal code, and release year. Keyboard models vary in size, reflecting different layouts and intended use. A size description includes a label and general characteristics such as key count range and layout style. Keyboard models are equipped with one type of switches that define typing feel and sound. A switch is described by its name, actuation force, and tactile behavior. Additional characteristics such as case material, mounting style, and sound profile may be documented to further describe a keyboard model.

# ERD Acuan

```uml
@startchen

entity KeyboardModel {
  Code <<key>>
  Name
  Year
  Material
  MountingStyle
  Sound
}

entity Size {
  Name <<key>>
  Layout
  IntendedUse
}

entity Switch {
  Name <<key>>
  ActuationForce
  TactileBehavior
}

relationship has_size {
}

relationship uses_switch {
}

KeyboardModel =N= has_size
has_size -1- Size

KeyboardModel =N= uses_switch
uses_switch -1- Switch

@endchen
```

# Lisensi

[Tatjana Stojanović, Kristina Jovanović, Sasa Lazarevic](https://doi.org/10.5281/zenodo.20497271) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
