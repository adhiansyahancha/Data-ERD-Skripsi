Here is the ER diagram for the given requirements:

```uml
@startchen

entity Salesperson {
  ID <<key>>
  Name
}

entity Commodity {
  ID <<key>>
  Type
}

entity Region {
  ID <<key>>
  Name
}

relationship sells {
  Price
}

Salesperson -(0,N)- sells
sells -(0,N)- Commodity
sells -(0,N)- Region

Region -(0,N)- sells

@endchen
```

In this ER diagram, we have three entities: Salesperson, Commodity, and Region. Each entity has two attributes: Name and ID, where ID is the primary key.

We also have a relationship called `sells`, which represents the relationship between Salesperson, Commodity, and Region. The `sells` relationship has an attribute called `Price`, which represents the price set by the salesperson for each commodity type in each region.

The cardinality rules are as follows:

- A Salesperson can sell multiple Commodities and Regions, and each Commodity and Region can be sold by multiple Salespersons.
- Each Commodity can be sold in multiple Regions, and each Region can have multiple Commodities sold.
- A Salesperson can set a different price for each Commodity type in each Region.
- Each Region can have multiple Salespersons selling Commodities, and each Salesperson can sell Commodities in multiple Regions.