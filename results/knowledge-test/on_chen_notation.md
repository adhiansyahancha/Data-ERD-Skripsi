# Pertanyaan
True or false: PlantUML has a feature to models ERD in Chen notation.

# Jawaban
**False.**

While PlantUML is a versatile tool for creating diagrams, it does not have a native, built-in syntax for **Chen notation** (the traditional "Entity-Relationship" model using diamonds for relationships, ovals for attributes, etc.).

Here is the breakdown:

1.  **What PlantUML supports for ERDs:** PlantUML primarily supports **Crow's Foot notation** (via the `entity` and `relationship` syntax) and **IDEF1X** style diagrams.
2.  **The Workaround:** Because PlantUML is based on a text-to-diagram engine, you *can* technically "fake" a Chen notation diagram using the **General Diagram** or **State Diagram** syntax (by manually placing shapes and connecting them), but there is no dedicated, structured feature or specific "Chen" mode for it.
