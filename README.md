# Lab 06 - Functions and File Handling

CS1033 Programming Fundamentals  
Department of Computer Science and Engineering, University of Moratuwa

## Overview

Two evaluated exercises focusing on modular function design, global vs. local state, and text file I/O:

1. **L6.E1** - Matrix product $AB^T$ split into four functions (`src/matrix.py`)
2. **L6.E2** - 10-digit NIC number generator from a file (`src/nic_generator.py`)

## Repository Layout

```text
.
├── data/
│   ├── input.txt          # Sample records for L6.E2
│   └── output.txt         # Generated NIC output
├── src/
│   ├── matrix.py          # L6.E1 Matrix A * Transpose(B)
│   └── nic_generator.py   # L6.E2 NIC generator
└── README.md
```

---

## Exercise L6.E1 - Matrix Product $AB^T$

Reads dimensions `n,m` and two integer matrices `A` and `B` into global 2D lists, validates row lengths (`Invalid Matrix`) and input parsing (`Error`), transposes `B`, multiplies $A \times B^T$, and prints the $n \times n$ result.

```mermaid
flowchart TD
    A([Start]) --> B[/Input dimensions n, m/]
    B --> C{Valid positive integers?}
    C -- No --> ERR[/Print: Error/]
    ERR --> Z([Stop])
    C -- Yes --> D["read_matrices(n, m)<br/>Populate global matrix_a and matrix_b"]
    D -- Row length != m --> INV[/Print: Invalid Matrix/]
    INV --> Z
    D -- Parse error --> ERR
    D -- Valid --> E["b_transposed = transpose_matrix(matrix_b)"]
    E --> F["result = multiply_matrices(matrix_a, b_transposed)"]
    F --> G["display_matrix(result)"]
    G --> Z
```

### Sample Run

```text
$ python src/matrix.py
Enter the dimension: 3,4
Enter Matrix A:
1 2 3 4
3 3 4 4
4 4 5 5
Enter Matrix B:
1 7 3 3
3 7 4 4
5 7 5 5
Matrix A X Transpose(B):
36 45 54
48 62 76
62 80 98
```

---

## Exercise L6.E2 - NIC Number Generator

Reads `name YYYY-MM-DD gender` lines from an input file and generates a 10-digit NIC:
- Digits 1–4: birth year (`YYYY`)
- Digits 5–7: day count from January 1st (accounting for leap years; `+500` for female)
- Digits 8–10: submission sequence number within that birth year (`001`, `002`, ...)

```mermaid
flowchart TD
    A([Start]) --> B[/Open input file and initialize year_counts = {}/]
    B --> C{More non-empty lines?}
    C -- No --> H[/Write all records to output.txt/]
    H --> Z([Stop])
    C -- Yes --> D["Split line into name, birth_date, gender"]
    D --> E["days = days_to_birthday(birth_date)<br/>(Feb = 29 on leap years)"]
    E --> F{"gender == 'F'?"}
    F -- Yes --> G["days = days + 500"]
    F -- No --> I["Increment year_counts[year]"]
    G --> I
    I --> J["nic = f'{year}{days:03d}{order:03d}'<br/>Append 'name nic' to output list"]
    J --> C
```

### Sample Input & Output

```bash
python src/nic_generator.py data/input.txt data/output.txt
```

```text
Saman 1990123001
Aruni 1990596002
Kumaran 1988065001
Nazar 1997267001
```
