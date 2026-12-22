# Descriptions

An employee has a name. A project has a name, a start, an end and a budget. An employee can lead several projects, but a project can only be led by exactly one employee.

# Reference solution

```json
{
  "EntityTypes": [
    "Employee, normal",
    "Project, normal"
  ],
  "RelationshipTypes": [
    "leads, normal"
  ],
  "assign": [
    "Employee, leads, (0,N)",
    "Project, leads, (1,1)"
  ],
  "has_attribute": [
    "Employee, Name, normal",
    "Project, Name, normal",
    "Project, Beginning, normal",
    "Project, End, normal",
    "Project, Budget, normal"
  ]
}
```

# Editor's note

Pengarang sebenarnya menyajikan ERD terlebih dahulu, kemudian memverbalkannya. Diagram aslinya menggunakan notasi Elmasri dan Navathe, yang menggunakan _Look Across_ untuk pembacaan kardinalitas tetapi _Look Here_ untuk pembacaan partisipasi. Penulisan ulang disini diseragamnkan menggunakan _Look Here_.

# Usage terms

[Albert Fleischmann, Stefan Oppl, Werner Schmidt, and Christian Stary](https://doi.org/10.1007/978-3-030-38300-8) granted them under [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
