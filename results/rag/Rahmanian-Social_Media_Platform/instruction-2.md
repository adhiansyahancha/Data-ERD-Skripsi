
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
Distance: 0.5941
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

[S2] Source: STOJANOVIC.md
Distance: 0.5989
## Concepts  
### Entities  
* Common nouns in a sentence (e.g., person, employee, airplane) are candidates for entity types in an Entity-Relationship diagram.
* Proper nouns in a sentence indicate entities.
* In the case of multiple consecutive nouns, pay attention to the last one. If the noun does not belong to the set S, where S = {Number, Code, Name, ID, Date, Type, Quantity, Address, Phone, FirstName, LastName}, it is likely referring to an entity type. Otherwise, the noun indicates an attribute.
* Every entity type must be relevant to the problem domain being modeled by the entity-relationship diagram.
* Nouns such as database, company, enterprise, bank, system, information, organization, and record are usually not suitable candidates for entity types. In general, nouns that establish the general context of the problem domain or refer to the business environment should not be considered as entity types.
* If an entity type has only a single instance and there is no need to track changes to its value over time, it is typically not modeled as a separate entity type but rather as an attribute.

[S3] Source: IMER.md
Distance: 0.6390
## Concepts  
### Entities and Attributes Extraction  
In this subsection, we are presenting how iMER extracted the potential entities and attributes by applying the Type Dependency based Rules (TDRs). In these rules, PrevTD represents the Previous TD while nextTD is for next TD with respect to the current TD under consideration. Basic_Attrib represents the basic forms of attributes, e.g., name, number, type, address, level, date, time, etc. From the existing work, it is commonly agreed that nouns, especially common nouns and Gerund are the potential entities while attributes appear as noun, adjective, possessive apostrophe or with indicators (e.g., number, name, date etc.). It is worth mentioning here that not all nouns are the candidate for entities or attributes, for example, database, system, company, record, etc.  
TDs are processed to extract the components of artefacts. In here, two-way iterations (forward and backward) are used. The first iteration is to find the entities and attributes by applying the TDRs. Once the entities and attributes are extracted in the forward iteration, iMER traces back to complete the names of artefacts in case of compound phrases.

[S4] Source: STOJANOVIC.md
Distance: 0.6406
### Relations  
* Transitive verbs are verbs that require a direct object and typically express a clear relationship between the subject (one entity) and the object (another entity).
* Adverbs and adverbial phrases in a sentence are candidates for relationship attributes in an Entity-Relationship diagram.
* A verb followed by a preposition such as “from,” “to,” “in,” or “on” may indicate a type of relationship.
* Relationships between entities of the same set suggest the need for a recursive relationship type.

[S5] Source: LINDSEY.md
Distance: 0.6411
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

Create a new ER diagram using this syntax for the following scenario. Do not add any information that is not described here and do not add any explanations:

We want to design a database for a system similar to Twitter. In this system, we will work with user data, tweets, hashtags, and more. The system should support many users. Each user will have a unique identifier, 'id.' Other important information about users includes: 'name', 'age', 'screen_name', 'followers_count', 'friends_count', 'statuses_count', 'language'. Users can have profile pictures, so a 'profile_image_url' will be stored. We also want to track the date each user was created. Like Twitter, a user can follow other users. Thus, each user can have multiple followers and follow multiple others. The date a user starts following another user should be recorded. Users can create tweets. When a user posts a tweet, some information related to the tweet should be recorded. Each tweet should have an 'id', 'text' (the tweet's content), 'creation_date', and the 'language' it is written in. When a tweet is posted, it can be liked by other users. We want to know if a tweet is liked or not. The 'like' field can be either 1 (liked) or 0 (not liked), and the total 'like_count' should be stored. Users can retweet tweets created by other users. If a tweet is retweeted, we need to record it. If retweeted, the 'retweet' field will be 1, otherwise 0, and the total 'retweet_count' will be stored. If a tweet is a retweet of another tweet, we want to know the parent tweet. For example, if 't2' is a retweet of 'tl', then 'tl' is the parent of 't2'. If a retweet, we need to store the original tweet. Tweets can contain hashtags, identified by text. Each hashtag can be in multiple tweets, and tweets can contain different hashtags. Hashtags are denoted by the '# symbol in text. Users can be mentioned in tweets. We want to track which users are mentioned in each tweet. Mentions are indicated with the @' symbol. Tweets can also contain URLs. We want to store both the short and long forms of URLs. We want to track location information. Each location has a unique identifier, its latitude and longitude, city, and country. Each user must specify their location. Tweets are created in a location, so we are interested in knowing the location of each tweet.

