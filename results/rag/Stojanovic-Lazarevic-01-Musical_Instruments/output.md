```uml
@startchen

entity Manufacturer {
  Name
  Location
  History
}

entity Instrument {
  SerialNo <<key>>
  ModelDesignation
  YearOfProduction
}

entity Category {
  Name
  ShortExplanation
}

relationship creates {
}

relationship grouped_into {
}

relationship undergoes {
  Date
  Description
  Cost
}

Manufacturer -(1,N)- creates
creates -(1,N)- Instrument

Instrument -(1,1)- grouped_into
grouped_into -(1,N)- Category

Instrument -(1,N)- undergoes
undergoes -(1,1)- Instrument

@endchen
```