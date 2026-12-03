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

Store -(1,1)- has
has -(1,N)- Salesperson

Salesperson -(1,N)- sells
sells -(1,N)- Commodity

Commodity -(1,N)- sells
sells -(1,N)- Region

@endchen
```
