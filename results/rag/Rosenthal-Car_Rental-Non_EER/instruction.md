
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
Distance: 0.6166
## Concepts  
### Entities  
* Common nouns in a sentence (e.g., person, employee, airplane) are candidates for entity types in an Entity-Relationship diagram.
* Proper nouns in a sentence indicate entities.
* In the case of multiple consecutive nouns, pay attention to the last one. If the noun does not belong to the set S, where S = {Number, Code, Name, ID, Date, Type, Quantity, Address, Phone, FirstName, LastName}, it is likely referring to an entity type. Otherwise, the noun indicates an attribute.
* Every entity type must be relevant to the problem domain being modeled by the entity-relationship diagram.
* Nouns such as database, company, enterprise, bank, system, information, organization, and record are usually not suitable candidates for entity types. In general, nouns that establish the general context of the problem domain or refer to the business environment should not be considered as entity types.
* If an entity type has only a single instance and there is no need to track changes to its value over time, it is typically not modeled as a separate entity type but rather as an attribute.

[S2] Source: LINDSEY.md
Distance: 0.6306
### Relationships  
The third basic concept in EER modeling is the relationship. This is used to represent associations of varying types between entities. An officer, for example, could be related to a unit by the relationship 'Assigned To'. The completed schema then makes it explicit that an officer is assigned to a unit, by connecting the two entities with a relationship. Weak entities are associated with their identifying owners by an identifying relationship.  
Relationships can capture a very large range of semantic meaning by the addition of relationship cardinality. Cardinality refers to constraints on the relationship. In other words, if every officer is assigned to one and only one unit, this is denned in the EER schema by adding a cardinality number to the relationship in the direction from the officer to the unit. Units, logically, would have many officers assigned, and this would be represented by an appropriate cardinality in the relationship direction from the unit to the officer. The graphical conventions used to depict cardinality will be shown in
the following section, and their usage will be more obvious.  
Additional constraints on relationships are referred to as partial and total participation. This can be visualized by considering the weak entity example above. Since a security clearance has no semantic meaning without an identifying relation to an owner officer entity, security clearance participation in that relation must be total. In other words, each and every instance of security clearance must participate in the identifying relationship with some officer entity, or it cannot exist in the schema. Conversely, it is possible to conceptualize a unit, perhaps newly formed, which has no officers assigned. This allowable meaning is represented by a partial participation relationship. A unit entity is allowed to exist without necessarily participating in a relationship with a particular officer. By combining participation and cardinality constraints on relationships, any conceivable association of entities can be modeled using EER techniques.  
Figure 10 is an example of a simple relationship.  
**Figure 10. Relationship of AATY to MEMBER**
```uml
entity MEMBER {
SSN <<key>>
ETHN
RACE
MEMBER_NAME {
SURNAME
FIRST
MIDDLE
POSITION
}
AWARD <<multi>>
}

entity AATY {
ACTIV_UIC <<key>>
ACTY_LANG_NAME
TOT_PERS <<derived>>
}

relationship assigned_to {
}

[S3] Source: LINDSEY.md
Distance: 0.6590
## Concepts  
### Entities  
The central object in the EER model is the entity, which represents a real world 'thing* with independent existence. It may be something with physical existence, such as an officer, or a concept, like a security clearance. Entities are described by properties, which are real world facts about an entity. They are also associated with other entities to capture additional information.  
Entities can be unique, and independently defined, or they can be dependent on the existence of another entity. Such entities are referred to as 'weak'. A security clearance entity is an example of a weak entity, since in the real world, it doesn't make sense to think of that entity without a related officer, who holds the clearance. Weak entities have their own attributes, and represent important real world concepts, but must be associated with an identifying owner to have meaningful semantic content.  
Figure 1 illustrates an entity type. (Editor's note: The editor rewrites the figure as PlantUML's diagram-as-code Chen notation.)  
**Figure 1. Entity Type**
```uml
@startchen
entity MEMBER {
}
@endchen
```  
Figure 2 is a weak entity type, having no useful semantic content without an identifying relationship.  
**Figure 2. Weak Entity Type**
```uml
entity SCRTY_CLEAR <<weak>> {
}
```

[S4] Source: IMER.md
Distance: 0.6682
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

[S5] Source: IMER.md
Distance: 0.6789
#### Object  
Object of the sentence contains entities. Normally it is hinted by the TD dobj(Verb, Noun). In the authors processed dobj to extract the entities, while in the authors also considered pobj TD.  
| Dependency | Explanation |
|---|---|
| dobj (A, B), iobj(A, B) & pobj(A, B) | iMER process objective decencies (dobj: direct object, iobj: indirect object and pobj: object of a preposition) to extract the artefacts. If neither B part contains the basic attributes, nor the operation in A gives the sense of inputting information (e.g., enter, inputted, save, add, has) and nor the previous TD is amod (adjectival modifier), then it is an entity. If compound appears before any of the object TDs, then entity will be extracted by combining the nouns in compound. |
| | If B part of the object TD contains basic attribute and the previous TD is amod or compound, then the attribute will be extracted by combining the A and B parts of previous TDs. |  
| Example | Logic |
|---|---|
| “A customer cancelled the reservation.” | From dobj(cancelled-3, reservation-5), entity “Reservation” is generated. |
| “The customer selected credit card for the payment.” | compound(card-5, credit-4), dobj(selected-3, card-5) suggested the entity “Credit Card”. |
| “A customer enters phone number” | compound(number-5, phone -4), dobj(enters-3, number-5) gives “Phone Number” as an attribute. |
| “A customer enters first name, last name and address” | From amod ( name-5 , first-4 ), dobj ( enters-3 , name-5 ), amod ( name-8 , last-7 ), dobj ( enters-3 , name-8 ), dobj ( enters-3 , address-10 ), attributes “first name, last name and address” are extracted. |

Create a new ER diagram using this syntax for the following scenario. Do not add any information that is not described here and do not add any explanations:

The current fleet of the car rental consists of cars, with a unique vehicle number recorded for each car. To determine the usage period of a car, the acquisition date is recorded for each car. Moreover, the acquisition price is also recorded for each car as well as the color. In addi- tion, each car is described by a car type designation and its range. The car rental has several different locations (e.g., in different towns). Cars can be rented at exactly one of the rental locations. A name is assigned to each location. Employees of the car rental are assigned to exactly one rental location. At least one employee works at each location. All employees of the car rental company are assigned an alphanumeric personnel number, and their first name and last name, date of birth and hire date are recorded. An employee may have one supervisor, can supervise any number of employees but not themselves. Customers of the car rental must be natural persons. When registering as customer, the first name, last name, date of birth as well as the date of registration are entered and a unique alphanumeric customer name is assigned. Customers of the car rental can rent any number of cars. A rental always refers to exactly one car. For a rental, the date of the rental and the due date are recorded in order to be able to determine if a car is overdue.

