# Extracting conceptual models from user stories with Visual Narrator

In this paper, we propose an automated approach called Visual Narrator based on natural language processing that extracts conceptual models from user story requirements. We choose this notation because of its popularity among (agile) practitioners and its focus on the essential components of a requirement: Who? What? Why? Coupled with a careful selection and tuning of heuristics, we show how Visual Narrator enables gen- erating conceptual models from user stories with high accuracy.

Visual Narrator applies heuristics from the conceptual model field to extract the relevant entities and their relationships. The result is a comprehensive conceptual model of the entire user story collection. A key use case for this output is to check the completeness and consistency of the entities and relationships the user stories talk about. For example, one could identify isolated entities that are not connected to others and viewpoints that have not been fully explored yet such as a role connected to very few entities.

## NLP heuristics for user story analysis

To extract meaningful models from natural language requirements, researchers have been proposing heuristic rules for the identification of entities and relationships whenever the text matches certain patterns of the given language (usually English). The purpose of this section is to select NLP heuristics that can be effectively employed to derive conceptual models from user stories. Our literature study on conceptual model generation identified the 23 heuristics.

| ID  | Rule head (if)                                            | Rule tail (then)                                          |
| --- | --------------------------------------------------------- | --------------------------------------------------------- |
| E1  | Noun                                                      | Potential entity                                          |
| E2  | Common noun                                               | Entity                                                    |
| E3  | Sentence subject                                          | Entity                                                    |
| E4  | Compound noun                                             | Take compound together to form entity                     |
| E5  | Gerund                                                    | Entity                                                    |
| R1  | Verb                                                      | Potential relationship                                    |
| R2  | Transitive verb                                           | Relationship                                              |
| R3  | Verb (phrase) linking the subject and an object           | Relationship                                              |
| R4  | Verb followed by preposition                              | Relationship including preposition                        |
| R5  | Noun–noun compound                                        | Non-hierarchical relationship between prefix and compound |
| H1  | Verb “to be”                                              | Subjects are children of parent object                    |
| H2  | Head of noun–noun compound                                | IS-A relationship between compound and head               |
| A1  | Adjective                                                 | Attribute of noun phrase main                             |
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

The table presents a simple version of each rule as an implication from a condition (the head) to a consequence (the tail). As an example, the first entity heuristic should be read as E1: ‘‘If a word is a noun, then it is a potential entity’’. The concise format and structure of user stories imply that not all heuristics are equally relevant. For example, user stories are not meant to include information about attributes or cardinality, thereby making those heuristics poorly relevant for our work. Other heuristics are still ignored by or too difficult for state-of-the-art part-of- speech taggers. For example, the mainstream Penn Tree- bank tags do not distinguish between gerunds and present participle. This exclusion process results in 11 heuristics that are particularly relevant for generating conceptual models from user stories. We explain and illustrate those 11 heuristics in the following.

### Entities and non-hierarchical relationships

The most basic heuristics in the literature specify that (1) nouns in a sentence denote an entity, and (2) verbs indicate a potential relationship. This prompts us to define the first two heuristics:

* E1: Every noun is a potential entity
* R1: Every verb is a potential relationship

Example A: Consider the user story "As a visitor, I want to create a new account". That comprises two nouns (visitor and account), and one verb (create) when we exclude role and means indicators. Rule E1 specifies to create two entities visitor and account, and rule R1 originates a relationship between these entities named as the verb: `create(visitor,account)`.

However, uncritically designating all nouns as entities would result in a conceptual model with superfluous entities. Previous authors have employed the distinction between proper nouns and common nouns to generalize some of the identified entities as more abstract instantiations. In general, common nouns are entities and proper nouns are instances of these entities that can be disregarded. Transitive verbs have a similar function, referencing an object in the sentence. These two phenomena lead to heuristics E2 and R2:

* E2: A common noun indicates an entity
* R2: A transitive verb indicates a relationship

To form relationships between entities, a sentence should contain three components: the subject, the object, and the verb (phrase) linking the previous two. The subject is certainly essential: in an active sentence, for instance, the subject is the initiator, the so-called agent, of the main action performed in the sentence. Therefore, it has its own heuristics:

* E3. The subject of a sentence is an entity
* R3. The verb (phrase) linking the sentence subject and an object forms the relationship between these two

Example B: Let us consider the story "As John the manager, I want to design a website." The sentence comprises two common nouns, one proper noun, and one transitive verb. The person John, a proper noun, can be generalized to his job description manager (E2). Therefore, John is an instance of entity manager. Note that this proper noun defines the entity John because heuristic E3 says that, no matter its type, the subject of a sentence leads to an entity. The transitive verb has website as its direct object and subject I which refers to John (R2). As we do not know whether the ability to design a website applies to John or to managers in general, we create entity `John` (E3) with relationship `design(John,website)` (R3). 

Concerning relationships, Omar et al. distinguish between two types of verbs that indicate relationships: general transitive verbs and verbs followed by a preposition. These prepositions significantly change the meaning of a relationship and are therefore captured in a separate heuristic: 

* R4: If a verb is followed by a preposition, then the preposition is included in the relationship name

Example C: For the user story As a visitor, I want to search by category, we first identify the subject I (E3). The sentence has no direct object. The preposition by (R4) changes the meaning of the relationship from searching something to searching by something. Therefore, we obtain the relationship `search_by(I,category)`. Since I refers to the functional role visitor, it results in the relationship `search_by(visitor,category)`.

### Compound nouns 
Compound nouns describe an entity that includes multiple words. Most often these are sequences of nouns or adjectives that precede a noun. To accurately construct a conceptual model, we consider the whole compound noun as the entity. Compound nouns are known to have many inherent relationships, as there are many ways to combine them. However, extracting this requires the synthesis of lexical, semantic, and pragmatic information, which is a complex task that can hardly lead to accurate results. Therefore, we limit ourselves to a simple heuristic proposed by Vela and Declerck by considering only compound nouns of length two:

* E4: Noun compounds are combined to form an entity
* R5: In noun–noun compounds, there is a non-hierarchical relationship between the prefix and compound

Example D: The compound noun "event organizer" leads to entity `event_organizer` (E4) and a "has" relationship `has_organizer(event,event_organizer)` (R5).

### Hierarchical relationships 
The ontology generation domain pays special attention to generalization relationships, often referred to as IS-A relationships. Tenses of the verb to be typically indicate a hierarchical relationship between two entities. The subject of the relationships on the left side of the verb is a specialization of the parent object on the right side of the verb to be: 

* H1: The verb 'to be' indicates a hierarchical relationship: the subject is taken as a specialization of the parent object 

In addition, Vela and Declerck note that the nouns in compounds have a generalization relationship. Compound noun entities are a form of a more abstract entity, e.g., `database_administrator` is a type of `administrator`. This is captured by the following heuristic: 

* H2: If a noun–noun compound exists, the prefix of the compound is the parent of the compound entity 

Example E: Consider the user story As a visitor, I can change my account password. Here, heuristics E4, E5, and H2 apply on noun compound 'account password'. We create compound entity `account_password` (E4), which is a type of password: `IS-A(account_password,password)`. In addition, we create a "has" relationship (R5) `has_password(account,account_password)`.
