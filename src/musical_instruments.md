# Descriptions

Manufacturers are responsible for creating instruments. Information about a manufacturer includes its name, location, and history. Instruments have identifying information such as a serial number, model designation, and year of production. Instruments are grouped into categories that reflect their general type and usage. Each category is described by a name and short explanation. Each instrument belongs to one category. Over time, instruments undergo maintenance and servicing. Details about maintenance include the date, a description of performed work, and associated cost. Maintenance information is recorded for instruments whenever servicing occurs.

# Reference solution

```uml
@startchen

entity Instrument {
  SerialNumber <<key>>
  ModelDesignation
  YearOfProduction
}
entity Manufacturer {
  Name
  Location
  History
}
entity Category {
  Name
  ShortExplanation
}
entity Maintenance {
  Date
  Description
  Cost
}

relationship produce {
}
relationship belong {
}
relationship undergo {
}

Manufacturer -(0,N)- produce
produce -(1,1)- Instrument

Instrument -(1,1)- belong
belong -(0,N)- Category

Instrument -(0,N)- undergo
undergo -(1,1)- Maintenance

@endchen
```
