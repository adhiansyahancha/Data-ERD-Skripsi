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

relationship has_salesperson {
}
relationship sells {
}

Store -(1,N)- has_salesperson
has_salesperson -(1,1)- Salesperson

Salesperson -(1,N)- sells
sells -(1,N)- Commodity
sells -(1,N)- Region

@endchen
```
