```uml
@startchen

entity Store {
  ID
  Name
}

entity Salesperson {
  ID
  Name
}

entity Commodity {
  ID
  Name
}

entity Region {
  ID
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
