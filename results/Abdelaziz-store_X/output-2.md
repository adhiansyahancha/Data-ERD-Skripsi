```uml
@startchen

entity Store {
  ID <<key>>
  Name
}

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

relationship sells {
  Price
}

Store -(1,1)- sells
sells -(1,N)- Salesperson
sells -(1,N)- Commodity
sells -(1,N)- Region

@endchen
```