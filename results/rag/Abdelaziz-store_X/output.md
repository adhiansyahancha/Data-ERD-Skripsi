```uml
@startchen

entity Salesperson {
  ID <<key>>
  Name
}

entity Commodity {
  ID <<key>>
  Name
}

entity Region {
  ID <<key>>
  Name
}

relationship sell {
  Price
}

Salesperson -(1,N)- sell
sell -(1,N)- Commodity
sell -(1,N)- Region

@endchen
```