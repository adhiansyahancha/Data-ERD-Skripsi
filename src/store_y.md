# Descriptions

Store Y has a lot of salespersons to sell their several commodities around the world. The store’s policy states that each region has only one salesperson who sells all the store’s commodities exclusively. A salesperson is permitted to distribute in many regions. The price of each commodity is set differently for each region. Assuming each entity has two attributes (name and ID), where ID is the primary key.

# Reference solution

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
relationship commodity_region {
  Price
}

Salesperson -(0,N)- sells
sells -(1,1)- Region

Commodity -(0,N)- commodity_region
commodity_region  -(0,N)- Region

@endchen
```

# Addendum

> Wrong answer: Alternative 1: Using 1:M:N ternary relation between REGION, SALESPERSON, and COMMODITY. Alternative 2: Using three binary relations. Alternative 3: Using only two binary relations, one is a N:M relation linking the SALESPERSON to the COMMODITY containing the price attribute and the other is a 1:M relation between the SALESPERSON and REGION.

> Right answer: Using two binary relations, the first is a 1:M relation between SALESPERSON and REGION entities, and the second is an N:M relation between COMMODITY and REGION relations with price as a relational attribute as the price of the COMMODITY is set different for each REGION

# Editor's note

Diagram aslinya menggunakan notasi Elmasri dan Navathe, yang menggunakan _Look Across_ untuk pembacaan kardinalitas tetapi _Look Here_ untuk pembacaan partisipasi. Penulisan ulang disini diseragamnkan menggunakan _Look Here_.

# Usage terms

[Noha Abdelaziz, Mohammed Farghally, Mostafa Mohammed, and Taysir Soliman](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1554089/full) granted them under [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
