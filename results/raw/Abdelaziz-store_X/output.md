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

Store -(1,N)- sells
sells -(1,N)- Salesperson
sells -(1,N)- Commodity
sells -(1,N)- Region

@endchen
```
