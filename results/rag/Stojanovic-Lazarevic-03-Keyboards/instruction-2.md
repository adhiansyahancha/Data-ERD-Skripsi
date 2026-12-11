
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

[S1] Source: LINDSEY.md
Distance: 0.6191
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

[S2] Source: LINDSEY.md
Distance: 0.6409
### Attributes  
Descriptive facts about entities are called attributes. They can be simple, single valued attributes, such as a social security number, or they might be multivalued, or even made up of other attributes. Composite attributes make it possible to represent data which may be handled as a whole sometimes, but in part at others. An officer's name might be a composite attribute, if it is used in full (Last, First, Middle) in some instances, and sometimes in part (Last only).  
A critical attribute concept is that of the key. A key attribute is one which uniquely defines the entity it describes. This allows distinguishing between instances of an entity type for which all other attributes are identical. Social security number is a very common key attribute. A related concept is that of the partial key. A partial key attribute uniquely describes a weak entity when concatenated with the key of the weak entity's identifying owner.  
A final very useful attribute type, is the derived attribute. This represents information which is not explicitly captured in the database, but may be determined, or calculated, from related information. The total number of officers assigned to a unit, for instance, could be calculated from the number of related officer entities for each instance of the unit entity. Total number assigned could then be assigned to the unit entity as a derived attribute.  
Figure 3 shows how a simple attribute is depicted graphically.  
**Figure 3. Attribute**
```uml
entity X {
MEMBER_NAME
}
```  
Figure 4 depicts a key attribute, and a partial key attribute.  
**Figure 4. Key Attribute and Partial Key Attribute**
```uml
entity X {
SSN <<key>>
}
```  
```uml
entity X {
SCRTY_INVST_DT <<partial>>
}
```  
Figure 5 illustrates a multivalued attribute (an attribute with a single meaning, for which an entity might have multiple instances).  
**Figure 5. Multivalued Attribute**
```uml
entity X {
AWARD <<multi>>
}
```  
Figure 6 represents a composite attribute.  
**Figure 6. Composite Attribute**
```uml
entity X {
MEMBER_NAME {
sURNAME
FIRST
MIDDLE
POSITION
}
}
```  
Figure 7 shows how a derived attribute is diagrammed.  
**Figure 7. Derived Attribute**
```uml
entity X {
TOT_PERS <<derived>>
}
```  
Figure 8 shows a partial completed entity with its descriptive attributes.  
**Figure 8. Member Entity**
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
```

[S3] Source: VISUAL-NARRATOR.md
Distance: 0.6484
### Compound nouns
Compound nouns describe an entity that includes multiple words. Most often these are sequences of nouns or adjectives that precede a noun. To accurately construct a conceptual model, we consider the whole compound noun as the entity. Compound nouns are known to have many inherent relationships, as there are many ways to combine them. However, extracting this requires the synthesis of lexical, semantic, and pragmatic information, which is a complex task that can hardly lead to accurate results. Therefore, we limit ourselves to a simple heuristic proposed by Vela and Declerck by considering only compound nouns of length two:  
* E4: Noun compounds are combined to form an entity
* R5: In noun–noun compounds, there is a non-hierarchical relationship between the prefix and compound  
Example D: The compound noun "event organizer" leads to entity `event_organizer` (E4) and a "has" relationship `has_organizer(event,event_organizer)` (R5).

[S4] Source: LINDSEY.md
Distance: 0.6558
**Figure 7. Derived Attribute**
```uml
entity X {
TOT_PERS <<derived>>
}
```  
Figure 8 shows a partial completed entity with its descriptive attributes.  
**Figure 8. Member Entity**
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
```  
Figure 9 represents a weak entity with its partial key.  
**Figure 9. SCRTY-CLEAR Weak Entity**
```uml
entity SCRTY_CLEAR <<weak>> {
SCRTY_INVST_DT <<partial>> {
YY
MM
DD
}
}
```

[S5] Source: VISUAL-NARRATOR.md
Distance: 0.6570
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

A keyboard model is described by a model name, internal code, and release year. Keyboard models vary in size, reflecting different layouts and intended use. A size description includes a label and general characteristics such as key count range and layout style. Keyboard models are equipped with one type of switches that define typing feel and sound. A switch is described by its name, actuation force, and tactile behavior. Additional characteristics such as case material, mounting style, and sound profile may be documented to further describe a keyboard model.

