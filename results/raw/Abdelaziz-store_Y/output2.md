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
}

relationship distributes {
}

relationship has_price {
}

Store -(1,N)- sells
sells -(1,N)- Salesperson

Salesperson -(1,N)- distributes
distributes -(1,1)- Region

Commodity -(1,N)- has_price
has_price -(1,1)- Region

@endchen
```
