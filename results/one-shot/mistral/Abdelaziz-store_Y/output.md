Here is the ER diagram for the given requirements:

```uml
@startchen

entity Salesperson {
  ID <<key>>
  Name
}
entity Commodity {
  ID <<key>>
  Name
}
entity Region {
  ID <<key>>
}

relationship sells_exclusively {
  RegionID
  Price
}

Salesperson -(1,1)- sells_exclusively
sells_exclusively -(0,N)- Region
sells_exclusively -(0,N)- Commodity

@endchen
```

In this ER diagram, we have three entities: Salesperson, Commodity, and Region. The Salesperson entity represents the store's salespersons, while the Commodity entity represents the commodities that the store sells. The Region entity represents the regions where the salespersons distribute the commodities.

The `sells_exclusively` relationship connects the Salesperson, Region, and Commodity entities. This relationship represents the fact that each salesperson sells all the store's commodities exclusively in one region. The `RegionID` and `Price` attributes are associated with the `sells_exclusively` relationship, representing the region ID and the price of each commodity in that region, respectively.

The cardinality constraints are as follows:

* A salesperson can sell exclusively in one region (1,1)
* A region can have one salesperson selling exclusively (1,1)
* A salesperson can distribute in many regions (0,N)
* A region can have many salespersons distributing commodities (0,N)
* A commodity can be sold by many salespersons in many regions (0,N)