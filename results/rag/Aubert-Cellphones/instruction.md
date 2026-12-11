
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

[S1] Source: IMER.md
Distance: 0.5948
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

[S2] Source: LINDSEY.md
Distance: 0.6326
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

[S3] Source: IMER.md
Distance: 0.6713
### Cardinalities and Modality Extraction  
Cardinality signifies how many instances of one entity can be associated with the instance of other entity. Cardinalities can be extracted by tracking the special indicators e.g., “many”, “more”, “each”, “all”, and “every”, similar approaches used in. This iteration of iMER is to extract the cardinalities of entities. Only those TDs that have the entities are processed and this made the iMER more efficient.

[S4] Source: LINDSEY.md
Distance: 0.6742
**Entity Constraint Conflicts.** When the cardinality of relationship between two entities varies across two or more schemas, it is termed an entity constraint conflict. This is shown by the one-to-one relation between `UNIT` and `ACTIVE_DUTY_MILITARY_MEMBE`R in the ADMI, as opposed to the one-to-many relation between `UNIT` and `COMMISSIONED_OFFICER` in the OPINS. As mentioned, this conflict results from the fact that `UNIT` in the OPINS database does not represent an equivalent entity to `UNIT` in the ADMI database. This is an example of interdependency of conflicts, where one type of conflict causes another conflict of a different type. In this case, solving one (renaming the OPINS `UNIT`) will also resolve the other. But as seen in the case of missing attributes under entity structure, an uncritical, isolated approach to resolution of semantic conflicts can become a circular problem. The resolution of one type results in new instances of a different type of conflict. For a true cardinality or participation constraint conflict, the re-engineering analyst needs to use the constraint that reflects the actual semantics of the application area of interest. Further research into this area of resolution strategy is suggested.

[S5] Source: VISUAL-NARRATOR.md
Distance: 0.6781
| A2  | Adverb modifying a verb                                   | Relationship attribute                                    |
| A3  | Possessive apostrophe                                     | Entity attribute                                          |
| A4  | Genitive case                                             | Entity attribute                                          |
| A5  | Verb “to have”                                            | Entity attribute                                          |
| A6  | Specific indicators (e.g., “number”, “date”, “type”, ...) | Entity attribute                                          |
| A7  | Object of numeric/algebraic operation                     | Entity attribute                                          |
| CA1 | Singular noun (+definite article)                         | Exactly 1                                                 |
| CA2 | Indefinite article                                        | Exactly 1                                                 |
| CA3 | Part in the form “More than X”                            | X...*                                                     |
| CA4 | Indicators many, each, all, every, some, any              | ??...*                                                    |  
The table presents a simple version of each rule as an implication from a condition (the head) to a consequence (the tail). As an example, the first entity heuristic should be read as E1: "If a word is a noun, then it is a potential entity". The concise format and structure of user stories imply that not all heuristics are equally relevant. For example, user stories are not meant to include information about attributes or cardinality, thereby making those heuristics poorly relevant for our work. Other heuristics are still ignored by or too difficult for state-of-the-art part-ofspeech taggers. For example, the mainstream Penn Treebank tags do not distinguish between gerunds and present participle. This exclusion process results in 11 heuristics that are particularly relevant for generating conceptual models from user stories. We explain and illustrate those 11 heuristics in the following.

Create a new ER diagram using this syntax for the following scenario. Do not add any information that is not described here and do not add any explanations:

A sim card have a format (mini-SIM, micro-SIM, etc.) and unique ICCID and IMSI numbers. A cellular network have an ITU region and a frequency band. A phone has one or two IMEI number, can connect to one or multiple cellular networks, and can hold zero, one or two sim cards. A contact (which is made of a name, a phone number and an email) can be stored either in the sim card or in the phone (in which case you can add a picture to the contact). Every phone must have at least one operating system installed on it, and an operating system has a name, a version and licence. Finally, an application (which is made of a name, a version number and a url) may or may not be compatible with a phone / operating system pair.

