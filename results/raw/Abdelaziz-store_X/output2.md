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

Store -(1,1)- sells
sells -(1,N)- Salesperson

Salesperson -(0,N)- sells
sells -(1,N)- Commodity

Commodity -(0,N)- sells
sells -(0,N)- Region

@endchen
```
