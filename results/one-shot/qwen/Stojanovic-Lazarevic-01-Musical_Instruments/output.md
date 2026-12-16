```uml
@startchen

entity Manufacturer {
  Name <<key>>
  Location
  History
}

entity Instrument {
  SerialNumber <<key>>
  ModelDesignation
  YearOfProduction
  Category <<key>>
}

entity Category {
  Name <<key>>
  Explanation
}

entity Maintenance {
  Date
  Description
  Cost
}

relationship creates {
}

relationship belongs_to {
}

relationship records {
}

Manufacturer -(0,N)- creates
creates -(1,N)- Instrument

Instrument -(1,1)- belongs_to
belongs_to -(1,N)- Category

Instrument -(0,N)- records
records -(1,N)- Maintenance

@endchen
```