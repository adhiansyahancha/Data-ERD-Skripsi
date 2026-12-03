# Teks deskripsi

Manufacturers are responsible for creating instruments. Information about a manufacturer includes its name, location, and history. Instruments have identifying information such as a serial number, model designation, and year of production. Instruments are grouped into categories that reflect their general type and usage. Each category is described by a name and short explanation. Each instrument belongs to one category. Over time, instruments undergo maintenance and servicing. Details about maintenance include the date, a description of performed work, and associated cost. Maintenance information is recorded for instruments whenever servicing occurs.

# ERD Acuan

```uml
@startchen

entity Instrument {
  SerialNumber <<key>>
  ModelDesignation
  YearOfProduction
}
entity Manufacturer {
  Name
  Location
  History
}
entity Category {
  Name
  ShortExplanation
}
entity Maintenance {
  Date
  Description
  Cost
}

relationship produce {
}
relationship belong {
}
relationship undergo {
}

Manufacturer -(0,N)- produce
produce -(1,1)- Instrument

Instrument -(1,1)- belong
belong -(0,N)- Category

Instrument -(0,N)- undergo
undergo -(1,1)- Maintenance

@endchen
```

# Catatan
Kasus ini terdapat di dua korpus dari pengarang yang sama, yaitu TEXTER dan [sebuah korpus yang terdiri dari 36 deskripsi](https://zenodo.org/records/23089130) (dinamakan "Stojanovic-Lazarevic" di sini).

# Lisensi

[Tatjana Stojanović dan Sasa Lazarevic](https://doi.org/10.5281/zenodo.20497271) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
