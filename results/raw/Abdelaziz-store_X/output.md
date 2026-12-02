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

relationship employs {
}
relationship sells {
}

Store -(1,1)- employs
employs -(1,N)- Salesperson

Salesperson -(1,N)- sells
sells -(1,N)- Commodity

Commodity -(1,N)- sells
sells -(1,N)- Region

@endchen
```
