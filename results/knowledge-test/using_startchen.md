# Pertanyaan
How to use @starchen in PlantUML?

# Jawaban
In PlantUML, `@starchen` is not a built-in native command. It is a **custom macro** (or a specific convention) often used in large-scale projects to handle **Star Schema** diagrams or specific **Star-shaped** architectural patterns.

Because it is not a standard PlantUML keyword, how you use it depends entirely on whether you have a custom library loaded or if you are trying to replicate a specific "Star" layout.

Here are the three ways to interpret and use it:

---

### 1. If you are using a Custom Library (Most Likely)
If you saw `@starchen` in a codebase, it is likely a **macro** defined in a `.puml` or `.include` file. To use it, you must include that file at the top of your diagram.

**Example:**
```plantuml
@startuml
!include "macros.puml"  ' This file contains the definition of @starchen

@starchen "Sales_Data" {
    Table "Fact_Sales" as F
    Table "Dim_Product" as P
    Table "Dim_Date" as D
    
    F -- P
    F -- D
}
@enduml
```
*Check your project folder for a file named `macros.puml`, `star.puml`, or similar to see how the macro is defined.*

---

### 2. If you want to create a "Star Schema" (Manual Way)
If you don't have a macro and just want to draw a Star Schema (a central Fact table connected to multiple Dimension tables), you should use the **Entity Relationship (ER)** or **Deployment** syntax.

To make it look like a "Star," use the `left to right direction` command to prevent the diagram from becoming a vertical mess.

**Example:**
```plantuml
@startuml
left to right direction

skinparam componentStyle uml2

package "Data Warehouse" {
    entity "Fact_Sales" as Fact {
        * sale_id
        * product_id
        * date_id
        * amount
    }

    entity "Dim_Product" as DimP {
        * product_id
        --
        * name
        * category
    }

    entity "Dim_Date" as DimD {
        * date_id
        --
        * full_date
        * year
    }

    entity "Dim_Store" as DimS {
        * store_id
        --
        * location
    }
}

' The "Star" connections
Fact -- DimP
Fact -- DimD
Fact -- DimS
@enduml
```

---

### 3. If you meant "Star" symbols (Styling)
If you are trying to put a star symbol ($\star$) in a label, PlantUML supports **Unicode**. You can simply paste the star into the label.

**Example:**
```plantuml
@startuml
node "Main Server" as S1
node "Backup Server" as S2

S1 -[#red]-> S2 : ⭐ Syncing
@enduml
```

---

### Summary Checklist
1. **Is it a custom macro?** Look for an `!include` line at the top of your file. If you don't have one, `@starchen` will throw an error.
2. **Is it a typo?** Check if you meant `@startuml` (the standard command to begin a diagram).
3. **Are you trying to draw a Star Schema?** Use the `entity` or `database` keywords and connect them all to one central node.
