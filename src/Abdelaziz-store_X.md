# Teks deskripsi

Store X has a lot of salespersons to sell their several commodities around the world. The store’s policy states that each salesperson is allowed to sell the store’s commodities in each region. Moreover, multiple salespersons are allowed to sell commodities in the same region. In this case, each salesperson can set a different price for each commodity type. Assuming each entity has two attributes (name and ID), where ID is the primary key.

# ERD Acuan

```uml
@startchen

entity Commodity {
  CMID <<key>>
  Name
}
entity Salesperson {
  SPID <<key>>
  Name
}
entity Region {
  RID <<key>>
  Name
}

relationship sell {
  Price
}

sell -(0,N)- Commodity
sell -(0,N)- Salesperson
sell -(0,N)- Region

@endchen
```

# Catatan
Diagram aslinya menggunakan notasi Elmasri dan Navathe, yang menggunakan _Look Across_ untuk pembacaan kardinalitas tetapi _Look Here_ untuk pembacaan partisipasi. Penulisan ulang disini diseragamnkan menggunakan _Look Here_.

Konteks verbatim:
> Wrong answer: Using three or two N:M binary relations between REGION, SALESPERSON, and COMMODITY entities instead of one ternary relationship.

> Right answer: Using only one N:M:P ternary relationship with price as a relationship attribute

# Lisensi

[Noha Abdelaziz, Mohammed Farghally, Mostafa Mohammed, Taysir Soliman](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1554089/full) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
