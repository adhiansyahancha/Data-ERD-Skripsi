```uml
@startchen

entity Store {
}
entity Salesperson {
}
entity Commodity {
}
entity Region {
}

relationship sells {
}
relationship has_price {
}

Store -(1,N)- sells
sells -(1,N)- Salesperson

Salesperson -(1,N)- sells
sells -(1,N)- Region

Commodity -(1,N)- has_price
has_price -(1,1)- Region

@endchen
```
