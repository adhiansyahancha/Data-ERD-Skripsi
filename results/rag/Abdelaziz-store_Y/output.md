```uml
@startchen

entity Store {
  Name
  ID <<key>>
}

entity Salesperson {
  Name
  ID <<key>>
}

entity Commodity {
  Name
  ID <<key>>
}

entity Region {
  Name
  ID <<key>>
}

relationship sells {
  Price
}

Store -(1,N)- sells
sells -(1,N)- Salesperson
sells -(1,N)- Commodity
sells -(1,1)- Region

@endchen
```