# Descriptions

Manufacturers are responsible for creating instruments. Information about a manufacturer includes its name, location, and history. Instruments have identifying information such as a serial number, model designation, and year of production. Instruments are grouped into categories that reflect their general type and usage. Each category is described by a name and short explanation. Each instrument belongs to one category. Over time, instruments undergo maintenance and servicing. Details about maintenance include the date, a description of performed work, and associated cost. Maintenance information is recorded for instruments whenever servicing occurs.

# Reference solution

```json
{
  "EntityTypes": [
    "Instrument, normal",
    "Manufacturer, normal",
    "Category, normal",
    "Maintenance, normal"
  ],
  "RelationshipTypes": [
    "produce, normal",
    "belong, normal",
    "undergo, normal"
  ],
  "assign": [
    "Manufacturer, produce, (0,N)",
    "Instrument, produce, (1,1)",
    "Instrument, belong, (1,1)",
    "Category, belong, (0,N)",
    "Instrument, undergo, (0,N)",
    "Maintenance, undergo, (1,1)"
  ],
  "has_attribute": [
    "Instrument, SerialNumber, key",
    "Instrument, ModelDesignation, normal",
    "Instrument, YearOfProduction, normal",
    "Manufacturer, Name, normal",
    "Manufacturer, Location, normal",
    "Manufacturer, History, normal",
    "Category, Name, normal",
    "Category, ShortExplanation, normal",
    "Maintenance, Date, normal",
    "Maintenance, Description, normal",
    "Maintenance, Cost, normal"
  ]
}
```

# Editor's note

Kasus ini terdapat di dua korpus dari pengarang yang sama, yaitu TEXTER dan [sebuah korpus yang terdiri dari 36 deskripsi](https://zenodo.org/records/23089130) (dinamakan "Stojanovic-Lazarevic" di sini).

# Usage terms

[Tatjana Stojanović and Sasa Lazarevic](https://doi.org/10.5281/zenodo.20497271) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
