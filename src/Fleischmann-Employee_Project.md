# Teks deskripsi

An employee has a name. A project has a name, a start, an end and a budget. An employee can lead several projects, but a project can only be led by exactly one employee.

# ERD Acuan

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

# Catatan
Pengarang sebenarnya menyajikan ERD terlebih dahulu, kemudian memverbalkannya. Diagram aslinya menggunakan notasi Elmasri dan Navathe, yang menggunakan _Look Across_ untuk pembacaan kardinalitas tetapi _Look Here_ untuk pembacaan partisipasi. Penulisan ulang disini diseragamnkan menggunakan _Look Here_.

# Lisensi

[Albert Fleischmann, Stefan Oppl, Werner Schmidt, dan Christian Stary](https://doi.org/10.1007/978-3-030-38300-8) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
