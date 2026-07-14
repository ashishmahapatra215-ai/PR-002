# 🔺 Pattern Generator & Number Analyzer

A simple, menu-driven Python program that prints star patterns (Right-angled Triangle, Pyramid, Left-angled Triangle) and analyzes a range of numbers for odd/even classification.

---

## 📌 Objective

To build a beginner-friendly, menu-based console application that demonstrates:
- Use of loops (`for`) and conditionals (`if`/`elif`/`else`) in Python
- String repetition for pattern printing
- Basic number analysis using the modulus operator
- Simple, interactive command-line user input handling

---

## 📝 Problem Statement

Design a Python program that presents the user with a menu of four operations:

1. Print a **Right-angled Triangle** pattern of `*`
2. Print a **Pyramid** pattern of `*`
3. Print a **Left-angled Triangle** pattern of `*`
4. **Analyze a Range of Numbers** and classify each number in the range as Odd or Even

The program should take the user's choice, request any additional input (like number of rows, or start/end of a range), and display the appropriate output. If an invalid choice is entered, the program should notify the user.

---

## 🔄 Program Flow

```mermaid
flowchart TD
    A([Start]) --> B[Print Welcome Message]
    B --> C[Display Menu: 1-4]
    C --> D[Take User Choice]
    D --> E{Choice?}

    E -->|1| F[Ask for rows]
    F --> G[Print Right-angled Triangle]
    G --> Z([End])

    E -->|2| H[Ask for rows]
    H --> I[Print Pyramid Pattern]
    I --> Z

    E -->|3| J[Ask for rows]
    J --> K[Print Left-angled Triangle]
    K --> Z

    E -->|4| L[Ask for start & end of range]
    L --> M[Loop through range]
    M --> N{Number % 2 == 0?}
    N -->|Yes| O[Print 'Even']
    N -->|No| P[Print 'Odd']
    O --> M
    P --> M
    M --> Z

    E -->|Invalid| Q[Print 'Ye Number invalid hai']
    Q --> Z
```

---

## 🧩 Menu Options

| Choice | Option                     | Input Required        | Output                                  |
|:------:|-----------------------------|------------------------|------------------------------------------|
| 1      | Right-angled Triangle        | Number of rows         | Increasing stars per row (`*`, `**`, ...) |
| 2      | Pyramid                      | Number of rows         | Centered-style increasing odd-count stars |
| 3      | Left-angled Triangle         | Number of rows         | Increasing stars per row                 |
| 4      | Analyze a Range of Numbers   | Start and End of range | Each number labeled Odd or Even          |
| Other  | Invalid choice               | —                       | Error message                            |

---

## ▶️ How to Run

```bash
python PR-02.py
```

Then follow the on-screen prompts to choose an option and enter the required values.

---

## 💻 Sample Output

```
Welcome to the Pattern Generator and Number Analyzer!

Select an option:
1. Right-angled Triangle
2. Pyramid
3. Left-angled Triangle
4. Analyze a Range of Numbers
Enter your choice: 1
Enter the number of rows for the pattern: 4
Pattern:
*
**
***
****
```

```
Enter your choice: 4
Enter the start of the range: 1
Enter the end of the range: 5
Number 1 is Odd
Number 2 is Even
Number 3 is Odd
Number 4 is Even
Number 5 is Odd
```

---

## ⚠️ Known Limitations

- **Pyramid (Option 2)** prints stars only, without the leading spaces normally used to create a true centered pyramid shape.
- **Left-angled Triangle (Option 3)** currently prints the same shape as the Right-angled Triangle — it does not use spaces to shift the stars leftward/rightward for a true left-angled look.
- **Range Analyzer (Option 4)** declares a `total` variable that is never used or displayed.
- No input validation for negative numbers, non-numeric input, or `start > end` in Option 4.

---

## 👤 Author

**[Your Name Here]**
*(Update this section with your name, roll number/course, and date, as applicable.)*

---

## 📂 File Reference

Source file: `PR-02.py`
