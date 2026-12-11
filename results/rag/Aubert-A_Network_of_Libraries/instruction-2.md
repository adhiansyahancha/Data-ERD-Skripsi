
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
Distance: 0.5937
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

[S2] Source: IMER.md
Distance: 0.6126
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

[S3] Source: IMER.md
Distance: 0.6562
#### Prepositions  
Prepositions represent the relationship between the nouns or pronouns and other words in the sentence.  
| Dependency | Explanation |
|---|---|
| nmod:of(A,B) | In authors considered A as attribute and B an entity for all cases. While we found that any part of nmod:of could either be an entity or attribute, depending on the sentence structure. |
| nmod:in(A,B) | In this TD, A might be an attribute and B is an entity. In authors presented the same concept. |
| nmod:to(A,B), nmod:for(A,B), nmod:from(A,B), nmod:as(A,B) | In these TDs, B will be the potential candidate for entity. |
| nmod:by(A,B), nmod:agent(A,B), nmod:with(A,B) | Agent indicates someone or something that performs an operation on the subject. If B part of TDs belong to the set of the basic attributes, then it will be an attribute, otherwise it might be an entity. |  
| Example | Logic |
|---|---|
| “Visitor selected the type of an event.” | nmod:of(type-3, event-5) implies attribute “Type” and “Event” as an entity. |
| “Card of the customer has an expiry date” | Based on nmod:of(card-1, customer-4), “Card” and “Customer” both are entities. |
| “Visitor entered the date of birth.” | nmod:of(date-3, birth-5) indicates “Date of birth” as an attribute. |
| “The system validates that a customer has enough funds in the account.” | Based on nmod:in(funds-9, account-12), “Fund” is an attribute and “Account” is the entity. |
| “The system displays a price to the customer.” | From nmod:to(displays-3, customer-7), “Customer” is the entity extracted. |
| “system starts displaying video feed for the coordinator.” | From nmod:for(displaying-3, coordinator-7), entity “Coordinator” is extracted. |
| “Information does not match received from the witness.” | nmod:from(received-5, witness-7) suggests the entity “witness”. |
| “As a visitor, I can create a new account.” | nmod:as(create-7, visitor-3) suggests “Visitor” entity. |
| “A branch is uniquely identified by the branch_number.” | nmod:agent(identified-5, branch_number-7) implies “branch_number” is an attribute. |
| “Name and address are entered by the customer” | nmod:by(entered-4, customer-7) has entity “Customer”. |

[S4] Source: IMER.md
Distance: 0.6639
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

[S5] Source: IMER.md
Distance: 0.6707
# iMER: Iterative Process of Entity Relationship and Business Proces Models Extraction from the Requirements  
## Contexts  
In this paper, we present an automated approach to extract the entity relationship and business process models from requirements, which are possibly in different formats such as general requirements, use case specification and user stories. Our approach is based on the efficient natural language processing techniques. It is an iterative approach of Models Extraction from the Requirements (iMER). iMER has multiple iterations where each iteration is to address a sub-problem. In the first iteration, iMER extracts the data entities and attributes. Second iteration is to find the relationships between data entities, while extracting cardinalities is in the third step.  
(Editor's note: There might be some mistakes, inconsistencies, and typos here in this document. The editor kept them as it is.)

Create a new ER diagram using this syntax for the following scenario. Do not add any information that is not described here and do not add any explanations:

You are asked to design a database for a network of libraries. Each library has a name, an address (made of a number, a street, and a zip), and have copies of documents available to borrow and to reserve. A document is of a particular kind (book, video, or disk), has a title, and an internal catalog number (that can be the ISBN, a barcode, etc.). There can be multiple copies of a document in the network, and each copy has a particular unique code. A copy of a document always “belongs” to a particular library, even when it is checked out. Furthermore, you want to be able to add the patrons in your database. A patron has a name, a unique library card number, and an email. A patron can reserve (put a hold on) multiple copies of documents for up to two weeks, and can borrow multiple copies of documents for one week if it is a video or a disk, and one month if it is a book. Of course, a copy can be borrowed by only one patron, but it can be put on hold for one patron while being borrowed.

