# Descriptions

An employee has a name. A project has a name, a start, an end and a budget. An employee can lead several projects, but a project can only be led by exactly one employee.

# Reference solution

```uml
@startchen

entity Employee {
  Name
}
entity Project {
  Name
  Beginning
  End
  Budget
}

relationship leads {
}

Employee -(0,N)- leads
leads -(1,1)- Project

@endchen
```

# Editor's note

Pengarang sebenarnya menyajikan ERD terlebih dahulu, kemudian memverbalkannya. Diagram aslinya menggunakan notasi Elmasri dan Navathe, yang menggunakan _Look Across_ untuk pembacaan kardinalitas tetapi _Look Here_ untuk pembacaan partisipasi. Penulisan ulang disini diseragamnkan menggunakan _Look Here_.

# Usage terms

[Albert Fleischmann, Stefan Oppl, Werner Schmidt, and Christian Stary](https://doi.org/10.1007/978-3-030-38300-8) granted them under [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
