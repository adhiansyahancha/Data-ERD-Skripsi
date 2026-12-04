# ER-Converter's heuristics

Here, a selection of the heuristics applied in the transformation from database specifications to the data modeling constructs is presented. These heuristics are gathered from past work [3,9,10] and some are newly formed. Some examples in terms of sentences are provided to illustrate the application of heuristics which are context dependent.

## Heuristics to determine entities

* Heuristic HE2: A common noun may indicate an entity type.
* Heuristic HE3: A proper noun may indicate an entity.
* Heuristic HE7: If consecutive nouns are present, check the last noun. If it is not one of the words in set S where S={number, no, code, date, type, volume, birth, id, address, name}, most likely it is an entity type. Else it may indicate an attribute type.

## Heuristics to exclude non-potential entity types candidates

* Heuristic HEX: A noun such as “record”, “database”, “company”, “system”, “information” and “organization” may not be a suitable candidate for an entity type. For example, “company” may indicate the business environment and should not be included as part of the entity types. Examples:
  * “An insurance company wishes to create a database to keep track of its operations.”
  * “An organization purchases items from a number of suppliers.

## Heuristics to determine attribute

* Heuristic HA6: Genitive case in the noun phrase may indicate an attributive function.
* Heuristic HA8: If a noun is followed directly by another noun and the latter belongs to set S where S={number, no, code, date, type, volume, birth, id, address, name}, this may indicate that both words are an attribute. Else it is most likely to be an entity.

## Heuristics to determine relationships

* Heuristic HR1: An adverb can indicate an attribute for relationship
* Heuristic HR4: A verb followed by a preposition such as “on”, “in”, “by” and “to” may indicate a relationship type. For example: “Persons work on projects.” Other examples include “assigned to” and “managed by”

## Heuristics to determine cardinalities

* Heuristic HC2: The adjective “many” or “any” may suggest a maximum cardinality. For example:
  * “A surgeon can perform many operations.”
  * “Each diet may be made of any number of servings.”
* Heuristic HC3: A comparative adjective “more” followed by the preposition “than” and a cardinal number may indicate the degree of the cardinality between two entities. For example: “Each patient could have more than one operation.”
