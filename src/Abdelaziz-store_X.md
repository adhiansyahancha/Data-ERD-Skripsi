# Teks deskripsi

Store X has a lot of salespersons to sell their several commodities around the world. The store’s policy states that each salesperson is allowed to sell the store’s commodities in each region. Moreover, multiple salespersons are allowed to sell commodities in the same region. In this case, each salesperson can set a different price for each commodity type.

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

sell -N- Commodity 
sell -N- Salesperson
sell -N- Region

@endchen
```

# Lisensi

[Noha Abdelaziz, Mohammed Farghally, Mostafa Mohammed, Taysir Soliman](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1554089/full) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
