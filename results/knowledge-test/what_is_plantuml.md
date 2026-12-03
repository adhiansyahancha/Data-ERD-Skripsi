# Pertanyaan
What is PlantUML? What are their features?

# Jawaban
### What is PlantUML?

**PlantUML** is an open-source tool and domain-specific language (DSL) that allows you to create diagrams from plain text files. 

Unlike traditional drawing tools (like Microsoft Visio, Lucidchart, or Draw.io) where you manually drag, drop, and align shapes, PlantUML follows a **"Diagram as Code"** philosophy. You write a simple script describing the relationships between components, and the tool automatically renders the visual diagram for you.

It is widely used in software engineering to document system architectures, workflows, and database schemas because it integrates seamlessly into version control systems (like Git) and CI/CD pipelines.

---

### Key Features of PlantUML

#### 1. Wide Variety of Diagram Types
PlantUML supports almost all standard UML (Unified Modeling Language) diagrams, as well as several others:
*   **UML Diagrams:** Sequence, Class, State, Activity, Use Case, Component, Deployment, and Object diagrams.
*   **Other Diagrams:** Gantt charts, JSON/XML visualizers, Mind Maps, WBS (Work Breakdown Structure), and C4 models.

#### 2. "Diagram as Code" Workflow
*   **Version Control Friendly:** Since diagrams are just text files, you can track changes, perform "diffs" between versions, and manage them in GitHub/GitLab just like source code.
*   **Consistency:** Because the tool handles the layout, you don't have to worry about perfectly aligning arrows or boxes. The layout engine ensures a consistent look across all diagrams.
*   **Easy Maintenance:** To change a relationship in a complex diagram, you simply change one line of text rather than hunting for a specific line and dragging a box to a new location.

#### 3. Extensive Integration
PlantUML is designed to live where developers work:
*   **IDE Plugins:** It has official plugins for **VS Code, IntelliJ IDEA, Eclipse, and NetBeans**, allowing for real-time previews as you type.
*   **Documentation Tools:** It integrates natively with **Markdown** (via extensions), **Confluence**, and **Jira**.
*   **CI/CD:** You can automate diagram generation as part of your build process (e.g., generating a new architecture diagram every time code is merged).

#### 4. Customization and Styling
While the tool handles the layout, you have significant control over the aesthetics:
*   **Styling:** You can define colors, fonts, line thicknesses, and skinparams (global styles).
*   **Layout Engines:** It uses **Graphviz** (for most diagrams) and **Java** to calculate the best way to arrange elements to avoid overlapping lines.

#### 5. Speed and Productivity
*   **Rapid Prototyping:** It is much faster to type `User -> Server : Login` than it is to open a tool, draw a box for "User," draw a box for "Server," and draw an arrow between them.
*   **Focus on Logic:** It allows architects and developers to focus on the *logic* of the system rather than the *pixel-perfect positioning* of the boxes.

---

### A Simple Example
To give you an idea of how simple it is, here is a **Sequence Diagram** written in PlantUML:

```plantuml
@startuml
Alice -> Bob: Hello Bob, how are you?
Bob --> Alice: I am good, thanks!
Alice -> Bob: Can you help me with this?
Bob -> Alice: Sure, what do you need?
@enduml
```

**The Result:** PlantUML takes that text and automatically generates a professional-looking sequence diagram with actors, arrows, and proper spacing.
