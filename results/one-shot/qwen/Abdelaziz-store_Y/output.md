```uml
@startchen

entity Salesperson {
  ID <<key>>
  Name
}
entity Region {
  ID <<key>>
  Name
}
entity Commodity {
  ID <<key>>
  Name
}
entity Price {
  ID <<key>>
  RegionID <<key>>
  CommodityID <<key>>
  PriceValue
}

relationship sells {
}
relationship distributes_in {
}
relationship has_price {
}

Salesperson -(1,N)- distributes_in
distributes_in -(1,N)- Region

Salesperson -(1,N)- sells
sells -(1,N)- Commodity

Region -(0,1)- has_price
has_price -(1,1)- Commodity
has_price -(1,N)- Price

@endchen
```