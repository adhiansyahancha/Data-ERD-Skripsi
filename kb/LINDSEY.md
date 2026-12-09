# A framework for classifying and resolving semantic conflicts using the enhanced entity-relationship model (D. A. Lindsey, Naval Postgraduate School, 1992)

## Contexts

(Editor's note: Any references to EER-specific concepts has been omitted from this document.)

Organizations have over time developed many disparate databases to manage information. These databases have been implemented using a wide variety of incompatible models, languages and storage methods. Migration of database systems to an integrated strategic Information Resource based architecture will require the interoperability of these diverse sources of data. Conflicts among these heterogeneous databases will impede consolidation efforts. 

This problem can be addressed in the near term by transforming the schemas of incompatible data organizations, such as hierarchical and relational, into a common data model which will capture all information contained in the original databases and make it available to the user in a unified form. The Enhanced Entity-Relationship model, which is both semantically rich and conceptually simple, can serve as an integrating model for combining the data from different databases.

### Three Officer Personel Administrative Databases

This chapter examines three actual administrative databases currently in use by various organizations within the Department of Defense to maintain information on commissioned officer personnel. DBMS and platform differences amongst these databases will be ignored except where these issues influence the effort to identify, and classify, semantic conflicts.

#### Active Duty Military Inventory (ADMI)

The ADMI database stores basic information of interest to the personnel administration function, such as name, rank, social security number, and date of birth, sex, race, etc. It also keeps data on marital status, number of dependents, and whether a member's spouse is also a member of the military. In addition to these facts, the ADMI database contains an extensive number of statistical elements concerning a member's status on original entry to military service. This includes height, weight, test form number, both raw and adjusted scores for the Armed Services Vocational Aptitude Battery (ASVAB), and place of entry into the service.

#### Officer Personnel Information System (OPINS)

OPINS stores similar common personnel information to that in the ADMI database, such as name, rank, sex, etc.. The data reflects important differences in the OPINS area of interest, however. It contains relatively detailed data about an officer's educational history, both civilian and military, as well as the military qualifications resulting from that training. The officer's promotion status and history is captured very explicitly, including year group, precedence number, and the dates of accession to each rank. The unit assignment data in OPINS differs from the brief essentials kept by the ADMI database in being far more extensive. Historical assignments, by billet number, primary and collateral duty, dates assigned, and projected rotation date for the current assignment are maintained for each officer.

#### Inactive Manpower and Personnel Management Information System (IMAPMIS)

IMAPMIS maintains the essential administrative data needed by the personnel function (name, rank, pay entry base date, etc.). It also stores a wide variety of unique information specific to the Naval Reserve manpower management process. This includes reserve unit affiliation, in addition to mobilization unit assignment, last paid drill, total credited drills, whether drills were voluntary or mandatory, and retirement points accumulated. The training data captured by the IMAPMIS is also the most extensive of the three systems, including the information available in both the OPINS and the ADMI databases, as well as data elements indicating reserve officer training accomplished by enlisted members, reserve mobilization training evolutions, and service experience in military operations. As was seen in the variation of informational content between the ADMI and OPINS databases, the specific facts recorded in the IMAPMIS reflect the different area of interest of its users.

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

AATY -1- assigned_to
assigned_to -N- MEMBER
```

Figure 11 illustrates the identifying relationship between a weak entity and it's identifying owner. The double diamond around the relationship specifies that it is an identifying relationship. The double line connecting the weak entity to the relationship is used to indicate the total participation of the weak entity. This is a condition of the identifying relationship, but not 22 restricted to this relationship type. Any relationship type can be constrained on either side by total participation.

**Figure 11. Identifying Relationship of SCRTY-CLEAR to MEMBER**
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

entity SCRTY_CLEAR <<weak>> {
  SCRTY_INVST_DT <<partial>> {
    YY
    MM
    DD
  }
  SCRTY_AGCY
}

relationship has <<identifying>> {
}

AATY -(0,1)- has
has -1- MEMBER
```

## Topics

### Entlty Level Conflicts (Problem)

Entity level conflicts occur when like real world entities have differing names (synonyms), or differing entities have identical names (homonyms). Entity structures as represented by the database schema may also conflict. A third entity level conflict occurs when relationship constraints between entities differs across two or more schemas.

**Naming Conflicts.** An example of a synonym problem is the entity `COMMISSIONED_OFFICER`, in the OPINS database, contrasted with the equivalent `MEMBER-OFR` in IMAPMIS. Both refer to instances of a particular commissioned Naval officer, but in an integrated schema, a single entity name must be specified. Similarly, IMAPMIS names a given course of college education for a given officer `EDUC`, but OPINS names the same entity `EDUCATION`. Relatively obvious dissimilarities such as this are simple to resolve, but all kinds of complex synonym conflicts can occur in real world cases.

Homonyms are a more serious problem, because in this case, different real world entities are given the same name. Identification of homonym conflicts requires more detailed dissection of each entity, to determine its actual meaning. When completely differing concepts are captured by like-named entities, this must be rigorously checked, since an uncritical mapping of the two into a single entity in the global schema will give a meaningless result. An example of homonyms is apparent when the `UNIT` entity from ADMI is compared with `UNIT` in OPINS. In the ADMI database, UNIT refers to an instance of a military activity, such as a ship or squadron. In OPINS, however the same name is given to an entity which is actually an officer's assignment to a given billet, at a given unit. It is obvious that even though identical names are assigned to these entities, a very different semantic content is represented in the two.

**Entity Structure Conflicts.** This is caused by overlapping or incomplete attribute sets for equivalent entities. This can arise due to failure of one database to include certain attributes captured by another because it was not considered of interest.

An example of missing attributes is found in `UNIT` which in the OPINS database does not include an attribute for the unit Zip code, while `UNIT` in the ADMI does. The designers of the OPINS did not choose to store this particular information. Likewise, LANGUAGE in the ADMI has an attribute for listening proficiency, while `LANGUAGE_SKILL` in OPINS contains an attribute for writing skill. Again, this results from differing areas of informational concern when the original databases were designed.

Overlapping attributes are found in `MEMBER_OFR` (IMAPMIS), which does not contain the member's name, contrasted with COMMISSIONED_OFFICER (OPINS), which does. This is due to the Generalization/Specialization relationship of `MEMBER-OFR` to `MEMBER` in IMAPMIS. The member's name is represented by an attribute of `MEMBER`. Thus the same information is present, but at a different level of the schema. Since OPINS captures information on a more limited population than IMAPMIS, the attributes are arranged in a different manner.

**Constraint Conflicts.** When the cardinality of relationship between two entities varies across two or more schemas, it is termed an entity constraint conflict. This is shown by the n-to-1 relation between `UNIT` and `ACTIVE_DUTY_MILITARY_MEMBER` in the ADMI, as opposed to the 1-to-n relation between `COMMISSIONED_OFFICER` and `UNIT` in the OPINS. If the structure of the entities manifesting a constraint conflict is indeed similar, this again indicates a basic semantic conflict regarding just what the databases are attempting to represent. It will be shown that in this particular instance, the constraint conflict actually results from a structure conflict because the two unit entities are dissimilar. However, constraint conflicts are independently a valid classification of semantic heterogeneity.

Another type of entity constraint conflict occurs when there is a difference in participation requirements for equivalent relationships in two databases. An example of this is given by the partial participation of `MEMBER` in the 'Has' relationship with `SCRTY-CLEAR` in the IMAPMIS. Contrast this with the total participation of `COMMISSIONED_OFFICER` in the 'Certified For' relationship with `SECURITY_REQUIREMENT` in the OPINS. This type of conflict arises from differing views of the informational domain by two groups of users. Since IMAPMIS defines the relationship of a generalization member to a security clearance (e.g., all members _may_ have a security clearance), the participation constraint conflicts with that of OPINS, which models total participation (all officers _must_ be certified for one and only one security requirement).

### Entlty Level Conflicts (Solution)

Naming, structure, and constraint conflicts amongst equivalent entities is resolved by suitably renaming, and combining attribute sets to form consolidated global schema entities. Suitable look-up tables are included for the global data definition in the global controller to map between these global schema names and the existing names utilized at the component database level. Analyzing the original semantic intention of the users might be required to resolve some entity constraint conflicts.

**Naming Conflicts.** An example of a synonym problem is the entity `COMMISSIONED_OFFICER`, in the OPINS database, contrasted with the equivalent `MEMBER_OFR` in IMAPMIS. Similarly, IMAPMIS names a given course of college education for a given officer `EDU`C, but OPINS names the same entity `EDUCATION`. For obviously equivalent entities such as these, the more fully detailed name should be chosen. Alternatively, a name from a standardized data definition which appropriately describes the global entity could be chosen.

An example of homonyms is apparent when the `UNIT` entity from ADMI is compared with `UNIT` in OPINS. In the ADMI database, `UNIT` refers to an instance of a military activity, such as a ship or squadron. In OPINS, however the same name is given to an entity which is actually an officer's assignment to a given billet, at a given unit. Homonym conflicts such as this usually arise because of inadequate specificity of the naming conventions employed. In this case, the UNIT entity in OPINS should be completely renamed as `DUTY_STATION_BILLET_ASSIGNMENT` to better reflect its intended meaning, with only those attributes which relate to an officers assignment to particular billets, current and historical. Remaining attributes of the OPINS UNIT entity which deal with the specific unit currently assigned will be included with the global unit entity.

It is appropriate here to mention the concept of organizationally standardized Fully Qualified Naming (FQN), on which much effort has been expended recently. FQN certainly reduces, and seeks to completely avoid, semantic conflict between data element names, and applies equally to entities and attributes. FQN specifies the semantic meaning of a data element in sufficient detail that confusion between merely similar elements is eliminated. Applied to the homonym example above, FQN would result in a name such as that suggested for OPINS, which more accurately indicates the semantic function which that entity fulfills (a record of an officer's billet assignments, and not simply information about the unit currently assigned to). Similarly, FQN for ADMI would result in a name closer to `CURRENT_UNIT_ASSIGNMENT`. This is a very over simplified treatment of the theory of Fully Qualified Names, and is included only to illustrate the current thrust of standardization efforts and of conventions and procedures available for resolution of this kind of conflict. Whatever approach is taken, the global controller's comprehensive definition includes mapping tables to allow decomposition of queries against global schema names back to the component databases.

**Entity Structure Conflicts.** An example of missing attributes is found in `UNIT` which in the OPINS database does not include an attribute for the unit Zip code, while `UNIT` in the ADMI does. Likewise, `LANGUAGE` in the ADMI has an attribute for listening proficiency, while `LANGUAGE` in OPINS contains an attribute for writing skill. The resolution of missing attribute conflicts is simple. The union of attribute sets is taken for equivalent entities, which ensures that all originally available data is included in the global schema. In resolving one conflict, however, the introduction of new conflicts should be avoided. This possibility is exemplified by the technique of taking unions of different attribute sets, which solves missing attribute problems, but which may raise new overlapping conflicts.

Overlapping attributes are found in `MEMBER_OFR` (IMAPMIS), which does not contain the member's name, contrasted with `COMMISSIONED_OFFICER` (OPINS), which does. This is due to the Generalization/Specialization relationship of `MEMBER_OFR` to `MEMBER` in IMAPMIS. The member's name is represented by an attribute of MEMBER. This is solved by decomposing `COMMISSIONED_OFFICER` into a Generalization/Specialization structure, segregating the appropriate attributes which apply to each part of the relationship. Choosing among remaining redundant, or overlapping attributes after this entity structure conflict is resolved requires more analysis.

Where two or more attributes from different databases represent truly equivalent data elements, the attribute with the most fully detailed name, definition, and accuracy, or a standardized data element, if available, should be chosen, and the redundant attributes excluded from the global schema. Returning to the example of overlapping attributes above, the NAME attribute from IMAPMIS would be the choice, since its specification is more semantically rich than either of the other two name attributes. The global controller needs in its detailed definition the appropriate look-up tables to match the chosen global entity to the corresponding attributes in the component databases. In this case, the more fully detailed choice is intuitive to the user, since the detailed definition of the IMAPMIS NAME attribute subsumes the definitions of the other two with no loss of meaning.

**Entity Constraint Conflicts.** When the cardinality of relationship between two entities varies across two or more schemas, it is termed an entity constraint conflict. This is shown by the one-to-one relation between `UNIT` and `ACTIVE_DUTY_MILITARY_MEMBE`R in the ADMI, as opposed to the one-to-many relation between `UNIT` and `COMMISSIONED_OFFICER` in the OPINS. As mentioned, this conflict results from the fact that `UNIT` in the OPINS database does not represent an equivalent entity to `UNIT` in the ADMI database. This is an example of interdependency of conflicts, where one type of conflict causes another conflict of a different type. In this case, solving one (renaming the OPINS `UNIT`) will also resolve the other. But as seen in the case of missing attributes under entity structure, an uncritical, isolated approach to resolution of semantic conflicts can become a circular problem. The resolution of one type results in new instances of a different type of conflict. For a true cardinality or participation constraint conflict, the re-engineering analyst needs to use the constraint that reflects the actual semantics of the application area of interest. Further research into this area of resolution strategy is suggested.

### Attribute Level Conflicts (Problem)

Attribute level conflicts cover the same conceptual range as the entity level. Attributes representing the same real world informational element can have differing names, or differing attributes identical names. Attribute structure conflict is analogous to entity structure conflict. Attribute constraint conflict differs from entity constraints since it is due not to relationship cardinality or participation constraints, but to differences in the attribute definition.

**Attribute Name Conflicts.** Like entity name conflicts, this category comprises synonyms and homonyms. The reasons for this type of conflict are the same as for the entity level. Samples of attribute synonyms from the databases of interest are `DESIGNATOR` (OPINS) and `DESIG` (IMAPMIS), as well as `ORIGINAL_SOURCE_CODE` (OPINS) and `SOURCE_OF_ COMMISSION` (ADMI). These both illustrate identical real world facts called by different names.

An example of homonyms is `UNIT_IDENTIFICATION_CODE` (ADMI) contrasted to `UNIT_IDENTIFICATION_CODE` (OPINS). These two identically named attributes represent different real world facts. The ADMI captures Department of Defense wide unit identification, while the same attribute in the OPINS is actually a composite attribute made up of `PARENT_UIC` and `ACTUAL_UIC` with the latter attribute corresponding to `UNIT_IDENTIFICATION_CODE`.

**Attribute Structure Conflicts.** These are similar to entity structure conflicts, and arise from information being represented by an atomic attribute in one database, and the same information as either two separate attributes, or part(s) of a composite attribute in another.

Equivalent information is captured by `RACE_ETHNIC` in ADMI, and the two attributes RACE and ETHNIC in the OPINS. This case demonstrates a single attribute to multiple attribute structure conflict. Alternatively, the real world value of an officer's warfare designator is represented by the atomic attribute DESIG in the OPINS, while the IMAPMIS database breaks this information down into` DESIG_CAT` and `DESIG_STAT`, which themselves are part of the composite attribute `DESIG`.

**Attribute Constraint Conflicts.** Unlike constraint conflict at the entity level, attribute constraint conflict occurs due to the detailed description of the attribute itself. Thus equivalent real world facts are represented by attributes which have different data definitions. This can be manifested as type clashes (e.g., character opposed to numeric), length clashes (e.g., larger or smaller number of characters in a given field), and range clashes (e.g., different allowable set of values for equivalent facts). Type conflict is quite common when dealing with databases designed for different operational implementations, while range and length conflict results more from semantic design choices.

An example of type and length clash is given by `SOCIAL_SECURITY_NUMBER` (ADMI), which is defined as a 4 byte packed integer, while the identical information is defined as a nine numeric integers (which can be handled as a string by modern processing techniques) for `SSN` (OPINS). The two Year/Month/Day attributes `DATE_OF_BIRTH` (ADMI) and `DOB` (IMAPMIS) are similarly mismatched, as the first is stored as a 3 byte packed integer, and the second as a 6 character string. 

Allowable value, or range, clash, is also illustrated by the two date attributes just noted. In the IMAPMIS, the member's date of birth is defined as having a value between January 1, 1900 and December 31, 1999. An incompatible range is defined for the ADMI, since the date of birth in this database can take on any 6 digit value which corresponds to a valid date (in other words, the date is only constrained to be a date, and could represent a value outside that allowed for the same date in the IMAPMIS).

### Attribute Level Conflicts (Solution)

Resolution of attribute level conflict covers the same conceptual range as the entity level. Appropriate renaming, and inclusion/ elimination of missing or overlapping attributes can successfully deal with naming and structure conflicts.

**Attribute Name Conflicts.**Like entity name conflicts, these comprise synonyms and homonyms. Samples of attribute synonyms from the databases of interest are `DESIGNATOR` (OPINS) and `DESIG` (IMAPMIS), as well as `ORIGINAL_SOURCE_CODE` (OPINS) and `SOURCE_OF_COMMISSION` (ADMI). These both illustrate identical real world facts called by different names.

An examples of homonyms is `UNIT_IDENTIFICATION_CODE` (ADMI) contrasted to `UNIT_DDENTD7ICATION_CODE` (OPINS). These two identically named attributes represent different real world facts. The ADMI defines the unit identification code as an 8-character code which captures Department of Defense wide unit identification, while the same attribute in the OPINS is defined as a standard 5-character Navy Unit Identification Code (UIC). The global controller will have look-up tables to allow mapping between global and component attributes in an identical manner to that discussed in the above section on entity conflicts.

**Attribute Structure Conflict.** This is illustrated by `RACE_ETHNIC` in ADMI, and the two attributes `RACE` and `ETHNIC` in the OPINS. This case demonstrates a single attribute to multiple attribute structure conflict. Alternatively, the real world value of an officer's warfare designator is represented by the atomic attribute DESIG in the OPINS, while the IMAPMIS database breaks this information down into `DESIG_CAT` and `DESIG_STAT`, which themselves are part of the composite attribute `DESIG`. The suggested resolution strategy for attribute structure conflict is to capture the available information at the finest granularity (i.e., using the largest number of attributes). If `RACE` and `ETHNIC` contain the same data as `RACE_ETHNIC`, then the global controller will decompose that query into the two atomic attributes. The same holds true for the designator information. In this way, no data is lost, and the additional flexibility to manipulate the available information in useful ways is gained over using the single combined attribute.

**Attribute Constraint Conflicts.** An example of type clash is give by `SOCIAL_SECURITY_NUMBER` (ADMI), which is defined as a 4-byte packed integer, while the identical information is defined as a 9-character string for `SSN` (OPINS). The two Year/Month/Day attributes `DATE_OF_BIRTH` (ADMI) and `DOB` (IMAPMIS) are similarly mismatched, as the first is stored as a 3-byte packed integer, and the second as a 6-character string. 

Allowable value, or range, clash, is also illustrated by the two date attributes just noted. In the IMAPMIS, the member's date of birth is defined as having a value between January 1, 1900 and December 31, 1999. An incompatible range is defined for the ADMI, since the date of birth in this database can take on any 6-digit value which corresponds to a valid date (in other words, the date is only constrained to be a date, and could represent a value outside that allowed for the same date in the IMAPMIS). 

To resolve both type and range clashes, the global schema attribute is redefined to subsume the definitions of the conflicting attributes. This strategy is a very rough rule of thumb at best, since it invites instances of inconsistent data, discussed below. The global controller will have to perform the translation and comparison functions described below to deal with the potential inconsistency.

### Entity Attribute Conflicts (Problem)

Entity attribute conflicts arise when equivalent information is represented as an attribute of one entity in a given database, but as a separate entity in another database. This situation arises, like other structural semantic conflicts, because of conceptual design choices concerning the desired organization of information. A particular data element might be considered to be part of the aggregate data defining an entity by one design team, but the same element(s) might be considered important enough to set aside as an independent entity by another team. As in other structural conflicts, entity attribute conflicts have the effect of placing corresponding information at different levels of the schema. 

An example of this is the member's security clearance information, which in the OPINS and IMAPMIS databases is represented as separate entities; `SCRTY_CLEAR` in the IMAPMIS, and `SECURITY_CLEARANCE` in the OPINS. The equivalent real world information (though less detailed) is stored by the ADMI as the composite attribute `SECURITY_INVESTIGATION`, and the atomic attribute `SECURITY_CLASSIFICATION`, both belonging to the `ACTIVE_DUTY_MILITARY_MEMBER` entity. Different views of the real world bring about these differing conceptual arrangements of the same information.

### Entity Attribute Conflicts (Solution)

An example of this is the member's security clearance information, which in the OPINS and IMAPMIS databases is represented as separate entities; `SCRTY_CLEAR` in the IMAPMIS, and `SECURITY_CLEARANCE` in the OPINS. The equivalent real world information (though less detailed) is stored by the ADMI as the composite attribute `SECURITY_INVESTIGATION`, and the atomic attribute `SECURITY_CLASSIFICATION`, both belonging to the `ACTIVE_DUTY_MILITARY_MEMBER` entity. Resolution of this type of semantic conflict proceeds by removing the appropriate attributes from the entity they describe in the separate database, and migrating them to the separate entity in the global schema. (This approach assumes that the global schema will always represent at a minimum the sum of independent entities from the separate databases, taking equivalence mapping into account. The global controller knows where to find the equivalent information among the component databases, even when the individual schemas present that information at different conceptual levels of organization. Thus there would be no case in which the attributes of an existing entity would be migrated to a higher order entity in the global schema. This is consistent with the basic philosophy of representing data in the global schema at the finest possible granularity.)
