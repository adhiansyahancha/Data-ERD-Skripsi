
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
Distance: 0.5671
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

[S2] Source: STOJANOVIC.md
Distance: 0.6148
## Concepts  
### Entities  
* Common nouns in a sentence (e.g., person, employee, airplane) are candidates for entity types in an Entity-Relationship diagram.
* Proper nouns in a sentence indicate entities.
* In the case of multiple consecutive nouns, pay attention to the last one. If the noun does not belong to the set S, where S = {Number, Code, Name, ID, Date, Type, Quantity, Address, Phone, FirstName, LastName}, it is likely referring to an entity type. Otherwise, the noun indicates an attribute.
* Every entity type must be relevant to the problem domain being modeled by the entity-relationship diagram.
* Nouns such as database, company, enterprise, bank, system, information, organization, and record are usually not suitable candidates for entity types. In general, nouns that establish the general context of the problem domain or refer to the business environment should not be considered as entity types.
* If an entity type has only a single instance and there is no need to track changes to its value over time, it is typically not modeled as a separate entity type but rather as an attribute.

[S3] Source: LINDSEY.md
Distance: 0.6170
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

[S4] Source: LINDSEY.md
Distance: 0.6306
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

[S5] Source: LINDSEY.md
Distance: 0.6582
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

Create a new ER diagram using this syntax for the following scenario. Do not add any information that is not described here and do not add any explanations:

Store X has a lot of salespersons to sell their several commodities around the world. The store’s policy states that each salesperson is allowed to sell the store’s commodities in each region. Moreover, multiple salespersons are allowed to sell commodities in the same region. In this case, each salesperson can set a different price for each commodity type. Assuming each entity has two attributes (name and ID), where ID is the primary key.

