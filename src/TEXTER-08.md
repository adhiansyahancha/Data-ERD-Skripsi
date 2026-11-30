# Teks deskripsi

An album can contain multiple songs, and each song belongs to exactly one album. One album can have multiple performers.

# ERD Acuan

```uml
@startchen
left to right direction

entity Album {
}
entity Performer {
}
entity Song {
}

relationship has {
}
relationship made_by  {
}

Album -(0,N)- has
has -(1,1)- Song

Album -(0,N)- made_by
made_by -(0,N)- Performer

@endchen
```

# Lisensi

[Tatjana Stojanović, Kristina Jovanović, Sasa Lazarevic](https://doi.org/10.5281/zenodo.20497271) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
