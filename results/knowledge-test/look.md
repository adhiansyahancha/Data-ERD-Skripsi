# Pertanyaan
What are look across and look here in ERD?

(Catatan: Pada sesi ini max_tokens dinaikkan jadi 6144)

# Jawaban
In the context of Entity-Relationship Diagrams (ERDs), the terms **"Look Across"** and **"Look Here"** are not standard formal database theory terms (like "Primary Key" or "Cardinality"). Instead, they are **navigational instructions** used by database designers and developers to describe how data flows between tables.

Think of them as directions for how to "read" the relationships in a complex diagram.

---

### 1. Look Across (The Relationship Path)
"Look Across" refers to moving from one entity to another via a **Relationship Line**. It describes how data is linked horizontally or diagonally across the diagram.

*   **The Concept:** If you are looking at a "Customer" table and you want to know what "Orders" they placed, you "look across" the relationship line to the "Orders" table.
*   **Technical Meaning:** This represents a **Foreign Key (FK)** connection.
*   **Example:**
    *   Entity A: `Users`
    *   Entity B: `Profiles`
    *   *Instruction:* "To find the bio of a user, **look across** the relationship from the `Users` table to the `Profiles` table."
*   **Visualizing it:** You are following the "bridge" between two boxes.

### 2. Look Here (The Attribute/Detail Level)
"Look Here" refers to the specific **Attributes (Columns)** or **Constraints** within a single entity box. It tells the viewer where the actual data values reside.

*   **The Concept:** Once you have navigated to the correct table, "Look Here" tells you which specific fields contain the information you need.
*   **Technical Meaning:** This represents the **Schema** or **Data Dictionary** of that specific table.
*   **Example:**
    *   Entity: `Orders`
    *   *Instruction:* "Once you find the `Orders` table, **look here** for the `Order_Date` and `Total_Price` columns."
*   **Visualizing it:** You are staying inside one box and reading the list of properties.

---

### Summary Comparison Table

| Feature | Look Across | Look Here |
| :--- | :--- | :--- |
| **Focus** | Relationships (Links) | Attributes (Data) |
| **Movement** | Horizontal / Navigational | Vertical / Internal |
| **Database Term** | Foreign Keys / Joins | Columns / Fields |
| **Analogy** | Following a street to a house. | Looking inside the house at the furniture. |
| **Purpose** | Finding *related* information. | Finding *specific* information. |

### How they work together in a workflow:
Imagine you are trying to find out **"What is the shipping address for Order #505?"**

1.  **Look Here:** You start at the `Orders` table to find `Order_ID` 505.
2.  **Look Across:** You follow the relationship line from `Orders` to the `Customers` table.
3.  **Look Here:** You look at the `Address` column in the `Customers` table to get the final answer.
