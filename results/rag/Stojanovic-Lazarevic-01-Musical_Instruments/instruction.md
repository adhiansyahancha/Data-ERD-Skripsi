
Assume the following for the writing of ER diagrams:

Write rule 1: An ER diagram must be opened with `@startchen` and closed with `@endchen`.

```uml
@startchen
...
@endchen
```

Write rule 2: An entity must be written with `entity NAME` followed with curly braces. The braces must be opened as block (newline). Entity names are capitalised as PascalCase.

```uml
entity Customer {
}
```

Write rule 3: An attribute must be written inside entity block and intended by two spaces. Attributes can be written inside an attribute block. An attribute can be keys (`<<key>>`), derived (`<<derived>>`), or multivalued (`<<multi>>`), but they cannot be written without its attributes first.

```uml
entity Customer {
  ID <<key>>
  Name {
    First
    Last
  }
}
```

Write rule 4: A relationship must be written with `relationship NAME` followed with curly braces. The braces must be opened as block (newline). Relationship names are not capitalised. Attributes can be written inside relationship.

```uml
relationship rent {
  Date
}
```

Write rule 5: Entites can be connected with other entites by writing its structural constraint (cardinalities). Cardinalities must be written with min-max notation. Use "Look Here" convention when writing cardinalities. The convention is explained after the writing rules.

```uml
Customer -(0,N)- rent
rent -(0,1)- Movie
```

Write rule 6: A weak entity can be denoted with ``<<weak>>`` and an identifying relatiosnhip can be denoted with ``<<identifying>>``, but they must be written after the name and before the braces.

```uml
entity Entity1 <<weak>> {
}

relationship relation1 <<identifying>> {
}
```

Write rule 7: Entities and relationships can be given aliases.

```uml
entity "Customer" as CUSTOMER {
}

relationship "can rent" as RENT {
}

CUSTOMER -(0,N)- RENT
RENT -(0,1)- MOVIE
```

---

Here is an example of an ERD, which expresses that Persons own no or several cars and that cars may be parked in one garage. Further that cars always have to be owned by at least one person:

```uml
@startchen

entity Person {
  Name
}
entity Car {
  NumberPlate
}
entity Garage {
  GarageNo
}

relationship owns {
}
relationship parked_in {
}

Person -(0,N)- owns
owns -(1,N)- Car

Car -(0,1)- parked_in
parked_in -(0,N)- Garage

@endchen
```
The example uses Look Here convention, where (for instance) Persons own no or several cars is specified by placing `-(0,N)-` across the relationship owns from Person entity.


Additional guidelines are presented below. The following excerpts are supplementary references. Use when relevant to the scenario. They must not override the ERD writing rules above or introduce information that is not stated in the scenario.

[S1] Source: STOJANOVIC.md
Distance: 0.6934
## Concepts  
### Entities  
* Common nouns in a sentence (e.g., person, employee, airplane) are candidates for entity types in an Entity-Relationship diagram.
* Proper nouns in a sentence indicate entities.
* In the case of multiple consecutive nouns, pay attention to the last one. If the noun does not belong to the set S, where S = {Number, Code, Name, ID, Date, Type, Quantity, Address, Phone, FirstName, LastName}, it is likely referring to an entity type. Otherwise, the noun indicates an attribute.
* Every entity type must be relevant to the problem domain being modeled by the entity-relationship diagram.
* Nouns such as database, company, enterprise, bank, system, information, organization, and record are usually not suitable candidates for entity types. In general, nouns that establish the general context of the problem domain or refer to the business environment should not be considered as entity types.
* If an entity type has only a single instance and there is no need to track changes to its value over time, it is typically not modeled as a separate entity type but rather as an attribute.

[S2] Source: LINDSEY.md
Distance: 0.7147
#### Officer Personnel Information System (OPINS)  
OPINS stores similar common personnel information to that in the ADMI database, such as name, rank, sex, etc.. The data reflects important differences in the OPINS area of interest, however. It contains relatively detailed data about an officer's educational history, both civilian and military, as well as the military qualifications resulting from that training. The officer's promotion status and history is captured very explicitly, including year group, precedence number, and the dates of accession to each rank. The unit assignment data in OPINS differs from the brief essentials kept by the ADMI database in being far more extensive. Historical assignments, by billet number, primary and collateral duty, dates assigned, and projected rotation date for the current assignment are maintained for each officer.

[S3] Source: STOJANOVIC.md
Distance: 0.7226
### Attributes  
* Adjectives in a sentence may indicate attributes of an entity type.
* Attributes of an entity type can also be nouns mentioned in the text in connection with that entity type. Such nouns often appear alongside possessive or relational verbs such as has, possesses, contains, is stored, is recorded, is tracked, etc., suggesting that the entity type possesses or contains certain properties.
* If a noun is used alongside another noun from the set S = {Number, Code, Name, ID, Date, Type, Quantity, Address, Phone, FirstName, LastName}, then both nouns are likely to indicate attributes of the entity type. Otherwise, the first- mentioned noun likely refers to an entity type.
* Possessives indicate ownership and can point to nouns that represent attributes of an entity type. Possessives are most commonly expressed through possessive pronouns, possessive adjectives, or possessive forms of nouns (e.g., employee’s salary).
* The results of mathematical operations, mathematical objects, and numerically expressed properties may indicate attribute value types of the corresponding entity types.

[S4] Source: IMER.md
Distance: 0.7262
### Relationships Extraction  
A verb, especially a transitive verb, represents the relationships between the entities. Verbs followed by the prepositions are also indications of relationships. TDs having entity in one part and verb in second are considered. If two dependencies of a sentence have a common verb, then the verb is considered as a relationship between the participating entities.  
| Dependency | Explanation |
|---|---|
| TDs having entity in one part and verb in second | If two dependencies of a sentence have a common verb, then the verb is considered as a relationship between the participating entities. |
| Entities with preposition “of” | Entities with preposition “of” are connected by the relationship “has”. |
| Prepositions “to”, “in”, “for”, and “from” | iMER attaches the prepositions (“to”, “in”, “for”, and “from”) with the main verb of relationships. |
| Comparative modifier “as” | However, in case of comparative modifier “as”, only the verb is considered as a relationship. |  
| Example | Logic |
|---|---|
| “The administrator manages branches.” | From nsub(manages-3, Administrator-2) & dobj(manages-3, branches-4), we have “Administrator (manages) Branches”. |
| “Card of the customer has an expiry date” | nmod:of(card-1, customer-4) implies “Customer (has) card”. |
| “A customer adds items to the cart.” | From TDs nsubj(adds-2, customer-2), dobj(adds-2, items-4) and nmod:to(adds-3, cart-7), relationships “Customer (adds) items”, “items (adds to) cart” and “Customer (adds) to cart” are extracted. |  
In UCSs, it might be possible that there is no direct relationship between the entities, i.e., entities do not appear in the same sentence. In this case, iMER will find a relationship from the flow of data.  
| Example | Logic |
|---|---|
| “A customer selects the date.” | root ( ROOT-0 , selects-3 ), det ( customer-2 , A-1 ), nsubj ( selects-3 , customer-2 ), det ( date-5 , the-4 ), dobj ( selects-3 , date-5 ) |
| “System displays the available booking dates.” | root(ROOT-0, displays-2), nsubj(displays-2, system-1), det(dates-6, the-3), amod(dates-6, available-4), compound(dates-6, booking-5), dobj(displays-2, dates-6), punct(displays-2, .-7). |  
In this example, “Customer” and “Booking” are not in the same sentence, but considering the flow of data (i.e., “Customer” is selecting a “date” in the first sentence that belongs to “booking” in the next) iMER generated relationship “Customer (selects) Booking.”

[S5] Source: LINDSEY.md
Distance: 0.7272
#### Active Duty Military Inventory (ADMI)  
The ADMI database stores basic information of interest to the personnel administration function, such as name, rank, social security number, and date of birth, sex, race, etc. It also keeps data on marital status, number of dependents, and whether a member's spouse is also a member of the military. In addition to these facts, the ADMI database contains an extensive number of statistical elements concerning a member's status on original entry to military service. This includes height, weight, test form number, both raw and adjusted scores for the Armed Services Vocational Aptitude Battery (ASVAB), and place of entry into the service.

Create a new ER diagram using this syntax for the following scenario. Do not add any information that is not described here and do not add any explanations:

Manufacturers are responsible for creating instruments. Information about a manufacturer includes its name, location, and history. Instruments have identifying information such as a serial number, model designation, and year of production. Instruments are grouped into categories that reflect their general type and usage. Each category is described by a name and short explanation. Each instrument belongs to one category. Over time, instruments undergo maintenance and servicing. Details about maintenance include the date, a description of performed work, and associated cost. Maintenance information is recorded for instruments whenever servicing occurs.

