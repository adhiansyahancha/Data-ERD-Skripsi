# Pertanyaan
How to use @startchen in PlantUML?

# Jawaban
In PlantUML, `@startchen` is not a standard built-in command like `@startuml`. Instead, it is a **custom macro** or a **preprocessor directive** used in specific environments (most commonly in certain documentation tools or custom company libraries) to define a specific "style" or "theme" for a diagram.

Here is how it is typically used and how you can implement it:

### 1. How it is used (The Syntax)
If your environment supports it, you place it at the very top of your PlantUML file, just like `@startuml`:

```plantuml
@startchen
title My Custom Diagram

Alice -> Bob: Hello
Bob -> Alice: Hi there!
@enduml
```

### 2. Why does it exist?
Because `@startchen` is not a native PlantUML command, it usually serves one of two purposes:

*   **Custom Styling:** It acts as a shortcut to load a specific set of colors, fonts, and skinparams (e.g., a "Chen" style for database schemas).
*   **Tool Integration:** Some documentation generators (like certain versions of Sphinx or custom internal tools) use these tags to trigger specific rendering engines or layouts.

### 3. How to make it work (If it's currently failing)
If you try to run `@startchen` and get an error saying "Unknown command," it means your PlantUML renderer doesn't know what it is. You can "define" it yourself using the `!define` or `!template` logic, or more commonly, by creating a **style file**.

**The standard way to achieve "Custom Styles" (The correct way to do what @startchen likely does):**

Instead of `@startchen`, you should use a **Style File**.

1.  Create a file named `chen_style.puml`:
    ```plantuml
    skinparam backgroundColor #FFFFFF
    skinparam sequenceMessageAlign center
    skinparam ParticipantPadding 20
    ' Add all your custom colors here
    ```

2.  Use it in your main diagram:
    ```plantuml
    @startuml
    !include chen_style.puml
    
    Alice -> Bob: Hello
    @enduml
    ```

### Summary Table
| Command | Type | Status |
| :--- | :--- | :--- |
| `@startuml` | Native | Standard command to start a diagram. |
| `@enduml` | Native | Standard command to end a diagram. |
| `@startchen` | **Custom** | A non-standard macro. Only works if your specific project/company has defined it in a library. |

**Recommendation:** If you found `@startchen` in a codebase you are working on, look for a file in that same folder ending in `.puml` or `.jar` that contains the definition for that style. If you are trying to start a new project, stick to `@startuml`.

