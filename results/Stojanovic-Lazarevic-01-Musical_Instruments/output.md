```uml
@startchen

entity Manufacturer {
  Name
  Location
  History
}

entity Instrument {
  SerialNumber <<key>>
  ModelDesignation
  YearOfProduction
}

entity Category {
  Name
  ShortExplanation
}

relationship creates {
}

relationship belongs_to {
}

relationship undergoes_maintenance {
  Date
  Description
  Cost
}

Manufacturer -(1,N)- creates
creates -(1,1)- Instrument

Instrument -(1,1)- belongs_to
belongs_to -(1,N)- Category

Instrument -(0,N)- undergoes_maintenance
undergoes_maintenance -(1,1)- Instrument

@endchen
```