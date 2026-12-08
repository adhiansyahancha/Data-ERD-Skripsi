# iMER: Iterative Process of Entity Relationship and Business Proces Models Extraction from the Requirements

In this paper, we present an automated approach to extract the entity relationship and business process models from requirements, which are possibly in different formats such as general requirements, use case specification and user stories. Our approach is based on the efficient natural language processing techniques.

It is an iterative approach of Models Extraction from the Requirements (iMER). iMER has multiple iterations where each iteration is to address a sub-problem. In the first iteration, iMER extracts the data entities and attributes. Second iteration is to find the relationships between data entities, while extracting cardinalities is in the third step. 

(Editor's note: There are some mistakes, inconsistencies, and typos here in this document. We preserved these errors verbatim.)

## Step 3: Analysis of TDs to Extract the ER Model

### Entities and Attributes Extraction

In this subsection, we are presenting how iMER extracted the potential entities and attributes by applying the Type Dependency based Rules (TDRs). In these rules, PrevTD represents the Previous TD while nextTD is for next TD with respect to the current TD under consideration. Basic_Attrib represents the basic forms of attributes, e.g., name, number, type, address, level, date, time, etc.

TDRs defined by analyzing the dependencies independently & w.r.t its co-occurrence TDs. To make the rules easy to understand, we presented them in Antecedent-Consequent format. Rules used by iMER to extract the entities and attributes are described in Appendix A.1 (in the algorithmic format).

From the existing work, it is commonly agreed that nouns, especially common nouns and Gerund are the potential entities while attributes appear as noun, adjective, possessive apostrophe or with indicators (e.g., number, name, date etc.). It is worth mentioning here that not all nouns are the candidate for entities or attributes, for example, database, system, company, record, etc.

TDs are processed to extract the components of artefacts. In here, two-way iterations (forward and backward) are used. The first iteration is to find the entities and attributes by applying the TDRs. Once the entities and attributes are extracted in the forward iteration, iMER traces back to complete the names of artefacts in case of compound phrases.

#### Subject

Nouns appearing in the subjective part of a sentence are the potential candidate for entity. In authors tried to process nsubj TD to extract the entity, while authors also processed nsubjpass to extract the entities.

While processing the sentences of different structures, it is noticed that the subject of the sentence might also contain the attributes. In TDs, the subjective part of the sentence is represented by nsubj(verb, noun). We processed the subjective dependencies based on the type of sentences: i.e. nsubj: nominal subject, nsubjpass: passive nominal subject, xsubj: controlling subject, csubj: clausal subject, csubjpass: clausal passive subject of the sentence. It is suggested that nsubj and nsubjpass contain entities or attributes.

| Dependency | Explanation |
|---|---|
| nsubj(A, B) & nsubjpass(A, B) | If B part of these TDs is not a member of the basic attributes set, then it is a potential entity (TDR1 & TDR2 in Appendix A). |

| Example | Logic |
|---|---|
| “The customer cancels the reservation.” | From this example along with other TDs, we get nsub(cancels-3, Customer-2) which indicating “Customer” as an entity. |
| “An offer is selected by the customer.” | From nsubjpass(selected-4, offer-2), “offer” is extracted as entity. |
| “ID and password are the basic information for login.” | TDs nsubj (information-7, ID-1) and nsubj (information-7, password-3) suggest the attributes “ID & password” |

#### Object

Object of the sentence contains entities. Normally it is hinted by the TD dobj(Verb, Noun). In the authors processed dobj to extract the entities, while in the authors also considered pobj TD.

| Dependency | Explanation |
|---|---|
| dobj (A, B), iobj(A, B) & pobj(A, B) | iMER process objective decencies (dobj: direct object, iobj: indirect object and pobj: object of a preposition) to extract the artefacts. If neither B part contains the basic attributes, nor the operation in A gives the sense of inputting information (e.g., enter, inputted, save, add, has) and nor the previous TD is amod (adjectival modifier), then it is an entity. If compound appears before any of the object TDs, then entity will be extracted by combining the nouns in compound (TDR3 in Appendix A). |
| | If B part of the object TD contains basic attribute and the previous TD is amod or compound, then the attribute will be extracted by combining the A and B parts of previous TDs (TDR4 & TDR5 in Appendix). |

| Example | Logic |
|---|---|
| “A customer cancelled the reservation.” | From dobj(cancelled-3, reservation-5), entity “Reservation” is generated. |
| “The customer selected credit card for the payment.” | compound(card-5, credit-4), dobj(selected-3, card-5) suggested the entity “Credit Card”. |
| “A customer enters phone number” | compound(number-5, phone -4), dobj(enters-3, number-5) gives “Phone Number” as an attribute. |
| “A customer enters first name, last name and address” | From amod ( name-5 , first-4 ), dobj ( enters-3 , name-5 ), amod ( name-8 , last-7 ), dobj ( enters-3 , name-8 ), dobj ( enters-3 , address-10 ), attributes “first name, last name and address” are extracted. |

#### Prepositions

Prepositions represent the relationship between the nouns or pronouns and other words in the sentence.

| Dependency | Explanation |
|---|---|
| nmod:of(A,B) | In authors considered A as attribute and B an entity for all cases. While we found that any part of nmod:of could either be an entity or attribute, depending on the sentence structure (TDR6 in Appendix A). |
| nmod:in(A,B) | In this TD, A might be an attribute and B is an entity (TDR7 in Appendix A). In authors presented the same concept. |
| nmod:to(A,B), nmod:for(A,B), nmod:from(A,B), nmod:as(A,B) | In these TDs, B will be the potential candidate for entity (TDR8 in Appendix A). |
| nmod:by(A,B), nmod:agent(A,B), nmod:with(A,B) | Agent indicates someone or something that performs an operation on the subject. If B part of TDs belong to the set of the basic attributes, then it will be an attribute, otherwise it might be an entity (TDR9 in Appendix A). |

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

#### Appositional modifier

The possessive form is to show relationship between the nouns.

| Dependency | Explanation |
|---|---|
| nmod:poss(A,B) | If A is an attribute, then B might be an entity. In authors possessive nouns are considered w.r.t to apostrophe. In our approach, along with the possessive apostrophes, we also processed possessive determiners and possessive (TDR10 in Appendix A). |

| Example | Logic |
|---|---|
| “The administrator enters customer’s address.” | In nmod:poss(address-6, customer-4), “Customer” is an entity while “address” is an attribute. |
| “The witness provided his name.” | nmod:poss(name-5, his-4) suggest “name” as an attribute. |

#### Adjectival modifier

An adjectival modifier is to modify the meaning of a noun/noun phrase.

| Dependency | Explanation |
|---|---|
| amod(A,B) | If B is adjective and A is not a basic attribute, then A might be an entity or by combining A and B, an attribute could be generated (TDR11 in Appendix A). While in authors considered A as an entity and B as an attribute in all cases. |

| Example | Logic |
|---|---|
| “System assign the initial level of emergency.” | amod(level-5, initial-4) implies “initial level” is an attribute. |
| “Coordinator determines that the witness is calling a fake crisis.” | amod(crisis-11, fake-10) suggests “Crisis” is an Entity. |

#### Compound Noun

| Dependency | Explanation |
|---|---|
| compound(A,B) | If this dependency does not appear before the subject or object TDs, then it is considered independently. If any word of the TD is representing the basic attribute, then the other might be an entity, otherwise entity is extracted by combining both words (TDR12 in Appendix). |

| Example | Logic |
|---|---|
| “The coordinator provides information (witness ID, first name, last name, phone number, and address).” | compound(ID-7, witness-6) suggests “Witness ID” attribute and “Witness” entity while compound(number-16, phone-15) indicates “Phone Number” attribute. |
| “The customer paid by credit card.” | In compound(card-6, credit-5) has “credit card” as entity. |

#### Conjunction

A conjunction illustrates the relationship between two elements.

| Dependency | Explanation |
|---|---|
| conj:and(A,B) , conj:or(A,B) | A & B might be the potential candidate for attributes (TDR13 in Appendix A). |

| Example | Logic |
|---|---|
| “A customer enters ID and password to login.” | In Conj:and(ID-4, password-6), both ID and password are the attributes. |

#### Gerund

Gerund appears as a noun in different TDs. Hence, iMER also processed it.

| Example | Logic |
|---|---|
| “System display the booking dates.” | With compound (dates-5, booking-4), “Booking” is taken as an entity. |

#### Pronoun

A pronoun represents the immediate actor/entity. Therefore, iMER replaces pronouns with their anaphors, i.e., the nouns to which they refer.

| Example | Logic |
|---|---|
| “User selects login option. He enters ID and password.” | In this example, pronoun in second sentence nsubj(enters-2, He-1) refers to the subject noun of first sentence “user” in nsubj(selects-2, user-1). Hence, “He” will be replaced with “User”. |
| “As a visitor, I can create a new account.” | In this sentence, TD nmod:as(create-7, visitor-3) contains entity and TD nsubj(create-7, I-5) contains pronoun. So, pronoun “I” will be replaced with “visitor”. |

### Relationships Extraction

A verb, especially a transitive verb, represents the relationships between the entities. Verbs followed by the prepositions are also indications of relationships.

In this iteration, iMER reuses the TDs to find the relationships. However, we only consider those TDs that have the entities in it, thus make the iMER more efficient. The rules followed by iMER to generate the relationships are listed in the annexure A.2. In these rules, “E” represents the entities extracted in the previous iteration.

TDs having entity in one part and verb in second are considered. If two dependencies of a sentence have a common verb, then the verb is considered as a relationship between the participating entities (TDR14 & TDR15 in Appendix A).

| Dependency | Explanation |
|---|---|
| TDs having entity in one part and verb in second | If two dependencies of a sentence have a common verb, then the verb is considered as a relationship between the participating entities (TDR14 & TDR15 in Appendix A). |
| Entities with preposition “of” | Entities with preposition “of” are connected by the relationship “has” (TDR16 & TDR17 in Appendix A). |
| Prepositions “to”, “in”, “for”, and “from” | iMER attaches the prepositions (“to”, “in”, “for”, and “from”) with the main verb of relationships (TDR18 to TDR22 in Appendix A). |
| Comparative modifier “as” | However, in case of comparative modifier “as”, only the verb is considered as a relationship (TDR23 in Appendix A). |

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

### Cardinalities and Modality Extraction

Cardinality signifies how many instances of one entity can be associated with the instance of other entity. Cardinalities can be extracted by tracking the special indicators e.g., “many”, “more”, “each”, “all”, and “every”, similar approaches used in. This iteration of iMER is to extract the cardinalities of entities. Only those TDs that have the entities are processed and this made the iMER more efficient. Rules related to the cardinality extraction are listed in the annexure A.3.

#### Adjective modifier

Adjective modifier (amod) relation might contain the cardinality. If the adjective part of the dependency contains any of the keyword (many, some, all, more, every, first or last), then the cardinality will be N (TDR24 in Appendix).

| Example | Logic |
|---|---|
| “A store has many branches.” | amod(branches-5, many-4) suggests the cardinality ‘N’. |

#### Number modifier

Number modifier (nummod) dependencies help to find the modality or cardinality. If keywords “at least” or “minimum” are the prefix of a number, then it is the modality. If the number has a prefix “at most”, “limit”, “maximum” or “no more than”, then this number is the cardinality (TDR25 in Appendix).

| Example | Logic |
|---|---|
| “Branch must be managed by at most 1 manager.” | nummod(manager-10, 1-9) represents the cardinality “1”. |

#### Determiner

Determiner (det) represents the cardinality of a subjective entity. If any of the keyword “many”, “some”, “each”, “more”, “all” appear as a determiner of an entity then the cardinality is N. If “a/an” appears in front of an entity, the cardinality is one (TDR26 in Appendix).

| Example | Logic |
|---|---|
| “Each product has an expiry date.” | det (product-2, Each-1) illustrate cardinality “1”. |

POST-tags, as a prefix with entities can help to extract the cardinality. For instance, if the entity is marked with NNS (Plural Noun), it might represent the N cardinality while entities marked with NN and NP should be the cardinality “1”.

## Appendix A

### Appendix A.1

Rules to extract entities and attributes.

```
TDR1.
if Dependency= nsubj(A, B) OR nsubjpass(A, B)
    if A=VB|VBN and B=Noun and B≠Basic_Attrib then
        If prevTD = “compound” then
            Entity.add(compound(B) + Compound(A))
        else Entity.add(nsubj(B))

TDR2.
if Dependency= (nsubj(A, B) OR nsubjpass(A, B))
    if A=VB|VBN and B=Noun and B = Basic_Attrib then
        If prevTD = “compound” then
            Attributes.add(compound(B) + Compound(A))
        else Attributes.add(nsubj(B))

TDR3.
if Dependencies= (dobj (A,B) OR iobj(A,B) OR pobj(A,B))
    if A=VB and B=Noun and B≠Basic_Attrib and prevTD≠”amod” and
    prevTD≠”advmod” and VB≠ ”entered” | “inputted” | “saved” |”added” |
    “has” then
        if prevTD = “compound” then
            Entity.add(compound(B) + Compound(A))
        else Entity.add(dobj(B))

TDR4.
if Dependencies= (dobj (A,B) OR iobj(A,B) OR pobj(A,B))
    if A=VB and B=Noun and (B = Basic_Attrib OR VB =”entered” |
    “inputted” | “saved” |”added” | “has”) then
        If prevTD = “compound” then
            Attributes.add(compound(B) + Compound(A))
        else Attributes.add(dobj(B))

TDR5.
if Dependencies= (dobj (A,B) OR iobj(A,B) OR pobj(A,B))
    if A=VB and B=Noun and (B = Basic_Attrib OR VB =”entered” |
    “inputted” | “saved” |”added” | “has”) then
        If (prevTD = “amod” || prevTD = “advmod”) and prev(B)=”JJ” then
            Attributes.add(amod(B) + amod(A))
        else Attributes.add(dobj(B))

TDR6.
if Dependency = nmod:of(A,B)
    if A=noun and B=Noun and A = Basic_Attrib and B≠Basic_Attrib then
        Entity.add(B)
        Attributes.add(A)
    if A=noun and B=Noun and A≠Basic_Attrib and B≠Basic_Attrib then
        Entity.add(A)
        Entity.add(A)
    if A=noun and B=Noun and A=Basic_Attrib and B=Basic_Attrib then
        Attributes.add(A + “of” + B)

TDR7.
if Dependency= nmod:in(A,B)
    if A=Noun and B=Noun then
        Entity.add(B)
        Attributes.add(A)

TDR8:
if Dependency= nmod:to(A,B) OR nmod:for(A,B) OR nmod:from(A,B)
OR nmod:as(A,B)
    if B=Noun then
        Entity.add(B)

TDR9.
if Dependencies = nmod:by(A,B) OR nmod:agent(A,B) OR
nmod:with(A,B)
    if B=Noun and B = Basic_Attrib then
        Attributes.add(B)
    else if B=Noun and B ≠ Basic_Attrib then
        Entity.add(B)

TDR10.
if Dependencies= nmod:poss(A,B)
    if A=Noun and B = Noun then
        Entity.add(B)
        Attributes.add(A)
    else if A=Noun and B= PREP ≠ Basic_Attrib then
        Attributes.add(B)

TDR11.
if Dependencies = amod(A,B)
    if A=Noun and B = JJ and A=basic_Attrib then
        Attributes.add(B + A)
    else if A=Noun and B=JJ and A ≠ Basic_Attrib and then
        Entity.add(A)

TDR12.
if Dependencies =compound(A,B) and nextTD≠nsubj and nextTD≠dobj
    if A=Noun and B = Noun and A=Basic_Attrib and B≠ Basic_Attrib then
        Attributes.add(B + A)
        Entity.add(B)
    else if A=Noun and B = Noun and A≠Basic_Attrib and B=
    Basic_Attrib then
        Attributes.add(A + B )
        Entity.add(A)
    else if A=Noun and B = Noun and A=Basic_Attrib and B=
    Basic_Attrib then
        Attributes.add(B+A)
    else if A=Noun and B = Noun and A≠Basic_Attrib and B≠
    Basic_Attrib then
        Entity.add(B+A)
    EndIf

TDR13.
if Dependencies = nmod:and(A,B) OR nmod:or(A,B)
    if A=Noun and B = Noun and A=Basic_Attrib and B= Basic_Attrib then
        Attributes.add(A)
        Attributes.add(B)
    else if A=Noun and B = Noun and A≠Basic_Attrib and B≠ Basic_Attrib
    then
        Entity.add(A)
        Entity.add(B)
```

### Appendix A.2

Rules to genrate relationships, carinalities and operations for flow

```
TDR14.
if nsubj(Verb, E1) & dobj(Verb, E2)
    relationship.add( E1 (Verb) E2)

TDR15.
if nsubjpass(VBN, E1) and (nmod:agent (VBN, E2) or nmod:by (VBN, E2))
    relationship.add ( E1 (VBN) E2)

TDR16.
if nmod:of (E1, E2)
    relationship.add(E1 (has) E2 )

TDR17.
if nsubj(Verb, E1) and dobj(VBN, E2) and nmod:of (E2, E3)
    relationship.add (E1 (VB) E2 )
    relationship.add ( E2 (“has”) E3 )

TDR18.
if nsubj(VB, E1) and dobj(VB, E2) and nmod:to (VB, E3)
    relationship.add (E1 (VB) E2)
    relationship.add (E2 (VB+ “to”) E3 )
    relationship.add(E1 (VB+ “to”) E3)

TDR19.
if nsubjpass(VBN, E1) and nmod:to (VBN, E2)
    relationship.add ( E1 (VBN + “to”) E2)

TDR20.
if nsubj(Verb, E1) and nsubjpass(VBN, E2) and nmod:to (VBN, E3)
    relationship.add (E1 (VB) E2 )
    relationship.add,(E1 (VBN + “to”) E3 )
    relationship.add ( E2 (VBN + “to”) E3)

TDR21.
if nsubj(VB, E1) and nmod:in (VB, E2)
    relationship.add ( E1 (VB +”in”) E2)

TDR22.
if nsubj(VB, E1) and nmod:for (VB, E2)
    relationship.add (E1 (VB + “for”) E2)

TDR23.
if nmod:as(VB, E1) and dobj (VB, E2)
    relationship.add ( E1 (VB) E2)
```


###  Appendix A.3

Rules to genrate carinalities.

```
TDR24.
if dependency = amod( E1, JJ)
    cardinalities.add ( E1 “>”JJ )

TDR25.
if dependency = nummod( E1, CD)
    cardinalities.add ( E1 “>” CD )

TDR26.
if dependency = det( E1, DT)
    if (DT=”Each” OR ”All” OR ”some” OR ”Any” OR “Many” OR
    “Every” OR “multiple”)
        cardinalities.add ( E1 “>” N )
    if (DT= “a” OR “an” )
        cardinalities.add (E1 “>” 1)


TDR 27.
if Dependencies= nsubj(A,B) OR nsubjpass(A,B) OR dobj (A,B) OR
iobj(A,B) OR pobj(A,B) OR iobj(A,B) OR nmod:to(A,B) OR mark(A,B)
    if A=VB and A ∈ {input, enter, fill, click, select, add, record, process,
    validate} then
        while (TD≠nsubj || nsubjpass || dobj || iobj || pobj || mark)
            if(TD.B==attributes)
                Input_Data.add(B)
            End if
        End While
    End if
End if

TDR 28.
if Dependencies= nsubj(A,B) OR nsubjpass(A,B) OR dobj (A,B) OR
iobj(A,B) OR pobj(A,B) OR iobj(A,B) OR nmod:to(A,B) OR mark(A,B)
    if A=VB and A ∈ {display, output, retrieve, show, view, print} then
        while (TD≠nsubj || nsubjpass || dobj || iobj || pobj || mark)
            if(TD.B==attributes)
                Output_Data.add(B)
            End if
        End While
    End if
End if

TDR 29.
if Dependencies= nsubj(A,B) OR nsubjpass(A,B) OR dobj (A,B) OR
iobj(A,B) OR pobj(A,B) OR iobj(A,B) OR nmod:to(A,B) OR mark(A,B)
    if A=VB AND A ∈ {get, send, prepare } then
        while (TD≠nsubj || nsubjpass || dobj || iobj || pobj || mark)
            if(B=’system’)
                if(TD.B==attributes AND )
                    Output_Data.add(B)
            Else if(B≠’system’)
                if(TD.B==attributes AND )
                    Input_Data.add(B)
        End While
    End if
End if

TDR 30.
if Dependencies= nmod:by(A,B) OR nmod:agent(A,B) OR
nmod:with(A,B)
    if A=VB and A ∈ {inputted, entered, filled, clicked, selected, added,
    recorded, processed, validateed} then
        while (TD≠ nmod:by || nmod:agent || nmod:with)
            if(TD.B==attributes)
                Input_Data.add(B)
            End if
        End While
    End if
End if

TDR 31.
if Dependencies= nmod:by(A,B) OR nmod:agent(A,B) OR
nmod:with(A,B)
    if A=VB and A ∈ {displayed, outputted, retrieved, showed, viewed,
    printed} then
        while (TD≠ nmod:by || nmod:agent || nmod:with)
            if(TD.B==attributes)
                Output_Data.add(B)
            End if
        End While
    End if
End if

TDR 32.
if Dependencies= nsubj(A,B) OR nmod:by (A,B)
    if A=VB and A ∈ {input, enter, fill, click, select, add, submit, choose}
    AND B=External Actor then
        User_Action.add(A)
    End if
    if A=VB and A ∈ {display, output, retrieve, show, view, print, calculate,
    process, update, delete, search. modify, edit, calculate, remove} AND
    B= System then
        System_Actions.add(A)
    End if
End if

TDR 33.
if Dependencies= nsubj(A,B) OR nmod:by (A,B)
    if A=VB and A ∈ {receive, accept, get, obtain, acquire, redeem}
        if B=System then
            User_Action.add(A)
        Else User_Action.add(A)
        End if
    End if
End if

TDR 34.
if Dependencies= xcomp(A,B) OR amod(A,B) OR neg(A,B)
    if A ||B ∈ {error, fail, wrong, invalid, incorrect, not} then
        Exceptions.add(B + A)
    End if
End if

TDR 35.
if Dependencies= (advcl:if(A,B) OR mark(A,if))
    Susyem_Actions.add (“if” + dobj.B + dobj.A)
    while (TD≠advmod)
        if(TD.B==attributes)
            System_Actions.add(B)
        End if
    End While
End if
if Dependencies= advmod(A,then) and advmod(A,else)
    Susyem_Actions.add (“then” + dobj.B + dobj.A)
    while (TD≠advmod)
        if(TD.B==attributes)
            System_Actions.add(B)
        End if
    End While
End if
if Dependencies= and advmod(A,else)
    Susyem_Actions.add (“else” + dobj.B + dobj.A)
    while (TD≠NULL)
        if(TD.B==attributes)
            System_Actions.add(B)
        End if
    End While
End if

TDR 36.
if Dependencies= nsubj(A,B) and A=”validate”
    Susyem_Actions.add (B + A)
    while (TD≠NULL)
        if(TD.B==attributes)
            System_Actions.add(B)
        End if
    End While
End if

TDR 37.
if Dependencies= nsubj(A,B) OR xcomp(A,B)
    if A ∈ {continue, restart, go, repeat} then
        System_Action.add(A + nummod.B || dobj.B)
    End if
End if
```
