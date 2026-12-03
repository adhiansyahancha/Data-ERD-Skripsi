# Pertanyaan
What are relationships and cardinalities in ERD?

# Jawaban
In Entity-Relationship Diagrams (ERD), **Relationships** and **Cardinalities** are the rules that define how different "things" (Entities) interact with each other in a database.

Think of **Entities** as the "Nouns" (e.g., Student, Course, Order) and **Relationships** as the "Verbs" (e.g., Enrolls in, Contains, Places).

---

### 1. What is a Relationship?
A relationship is an association between two or more entities. It describes how data in one table relates to data in another.

*   **Example:** A "Student" **enrolls in** a "Course."
    *   *Student* and *Course* are the Entities.
    *   *Enrolls in* is the Relationship.

In a diagram, relationships are usually represented by lines connecting the entities, often with a verb written on the line.

---

### 2. What is Cardinality?
Cardinality defines the **numerical constraints** of a relationship. It answers the question: *"How many instances of Entity A can be associated with how many instances of Entity B?"*

There are three primary types of cardinality:

#### A. One-to-One (1:1)
One instance of Entity A is associated with exactly one instance of Entity B, and vice versa.
*   **Real-world Example:** A **Person** has one **Passport**, and a Passport belongs to only one Person.
*   **Database Logic:** You can often combine these into a single table, but they are kept separate for security or organizational reasons.

#### B. One-to-Many (1:N) — *The most common type*
One instance of Entity A can be associated with many instances of Entity B, but an instance of Entity B is associated with only one instance of Entity A.
*   **Real-world Example:** One **Mother** can have many **Children**, but each Child has only one biological Mother.
*   **Database Logic:** The "Many" side usually holds a **Foreign Key** (a reference) to the "One" side. (e.g., The *Children* table would have a `mother_id` column).

#### C. Many-to-Many (M:N)
Many instances of Entity A can be associated with many instances of Entity B.
*   **Real-world Example:** A **Student** can enroll in many **Courses**, and a **Course** can have many **Students** enrolled in it.
*   **Database Logic:** Relational databases cannot link these directly. You must create a **Junction Table** (or Associative Entity) in the middle.
    *   *Example:* A table called `Enrollments` would sit between `Students` and `Courses`, containing `student_id` and `course_id`.

---

### 3. Summary Table

| Relationship Type | Notation | Example | Logic |
| :--- | :--- | :--- | :--- |
| **One-to-One** | 1 : 1 | Person $\leftrightarrow$ Passport | Unique pairing. |
| **One-to-Many** | 1 : N | Department $\rightarrow$ Employees | One parent, many children. |
| **Many-to-Many**| M : N | Authors $\leftrightarrow$ Books | Complex web of connections. |

---

### 4. Modality (Optional but Important)
While Cardinality tells you "how many," **Modality** (or Optionality) tells you "is it required?"

*   **Mandatory (Total Participation):** An entity *must* participate in the relationship. (e.g., Every *Order* must have a *Customer*).
*   **Optional (Partial Participation):** An entity *can* exist without the relationship. (e.g., A *Customer* can exist in your database without having placed an *Order* yet).

**In a diagram, this is often shown as:**
*   A solid line (Mandatory)
*   A dashed line (Optional)
