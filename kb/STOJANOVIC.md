# Evaluating the Role of Heuristics in LLM-Based Extraction of Entity-Relationship Models (T. Stojanović, K. Jovanović, and S. D. Lazarević, E-Business Technologies Conference Proceedings, 2025)

## Context

Translating natural language requirements into precise conceptual models is a challenging and very important step in software development. This paper investigates the effectiveness of combining modelling heuristics with large language models for extracting Extended Entity-Relationship (EER) models from text. 

(Editor's note: EER-specific heuristics has been omitted, but it might have missed some.) 

## Concepts

### Entities

* Common nouns in a sentence (e.g., person, employee, airplane) are candidates for entity types in an Entity-Relationship diagram.
* Proper nouns in a sentence indicate entities.
* In the case of multiple consecutive nouns, pay attention to the last one. If the noun does not belong to the set S, where S = {Number, Code, Name, ID, Date, Type, Quantity, Address, Phone, FirstName, LastName}, it is likely referring to an entity type. Otherwise, the noun indicates an attribute.
* Every entity type must be relevant to the problem domain being modeled by the entity-relationship diagram.
* Nouns such as database, company, enterprise, bank, system, information, organization, and record are usually not suitable candidates for entity types. In general, nouns that establish the general context of the problem domain or refer to the business environment should not be considered as entity types.
* If an entity type has only a single instance and there is no need to track changes to its value over time, it is typically not modeled as a separate entity type but rather as an attribute.

### Attributes

* Adjectives in a sentence may indicate attributes of an entity type.
* Attributes of an entity type can also be nouns mentioned in the text in connection with that entity type. Such nouns often appear alongside possessive or relational verbs such as has, possesses, contains, is stored, is recorded, is tracked, etc., suggesting that the entity type possesses or contains certain properties.
* If a noun is used alongside another noun from the set S = {Number, Code, Name, ID, Date, Type, Quantity, Address, Phone, FirstName, LastName}, then both nouns are likely to indicate attributes of the entity type. Otherwise, the first- mentioned noun likely refers to an entity type.
* Possessives indicate ownership and can point to nouns that represent attributes of an entity type. Possessives are most commonly expressed through possessive pronouns, possessive adjectives, or possessive forms of nouns (e.g., employee’s salary).
* The results of mathematical operations, mathematical objects, and numerically expressed properties may indicate attribute value types of the corresponding entity types.

### Relations

* Transitive verbs are verbs that require a direct object and typically express a clear relationship between the subject (one entity) and the object (another entity).
* Adverbs and adverbial phrases in a sentence are candidates for relationship attributes in an Entity-Relationship diagram.
* A verb followed by a preposition such as “from,” “to,” “in,” or “on” may indicate a type of relationship.
* Relationships between entities of the same set suggest the need for a recursive relationship type.

### Cardinalities

* Phrases such as “at least one,” “exactly one,” “at most one,” “more,” “can,” and “must” indicate cardinalities of relationships.
* The adjective “more” followed by the preposition “than” and a cardinal number may indicate the degree of cardinality between two entities—specifically the lower bound.
* If entities from the first set cannot be uniquely identified without entities from the second set, this indicates both identification and existential dependency of the second set on the first, which is expressed by a Strong-Weak relationship

### Other

*  If a real-world object has, or can have, multiple distinct and meaningful properties, it should be modeled as an entity; if it is simple and lacks interesting properties, it should be modeled as an attribute.
*  If a real-world object has a complex structure, it can be modeled as: a single composite attribute – the simplest but least precise approach, multiple simple attributes – more precise and appropriate when there is no dependency between them and values do not repeat, a separate entity – the most precise but also the most resource-intensive; used when there is dependency among attributes or when the entity can have multiple values.
*  If different terms or word forms appear in the text that may refer to the same concept, all such terms should be considered potential synonyms and unified into a single concept in the model (entity, attribute, or relationship).
*  If an entity type has only one attribute and participates in only one relationship with another entity type, it will most likely be transformed into an attribute of that other entity type.
*  If heuristics are in conflict, domain analysis takes precedence. If a concept plays an essential role in the domain, it should be modeled as an entity, regardless of formal grammatical indications.
