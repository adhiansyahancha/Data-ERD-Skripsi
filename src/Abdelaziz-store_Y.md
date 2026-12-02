# Teks deskripsi

Store Y has a lot of salespersons to sell their several commodities around the world. The store’s policy states that each region has only one salesperson who sells all the store’s commodities exclusively. A salesperson is permitted to distribute in many regions. The price of each commodity is set differently for each region.

# ERD Acuan

```uml
@startchen

entity Commodity {
  CMNo <<key>>
  Name
}
entity Salesperson {
  SPNo <<key>>
  Name
}
entity Region {
  RNo <<key>>
  Name
}

relationship sell {
}
relationship Commodity_Region {
  Price
}

Salesperson -1- sell
sell -N- Region

Commodity -N- Commodity_Region 
Commodity_Region -N- Region

@endchen
```

# Lisensi

[Noha Abdelaziz, Mohammed Farghally, Mostafa Mohammed, Taysir Soliman](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1554089/full) mengizinkan di bawah [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
