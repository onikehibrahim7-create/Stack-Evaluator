# DCOMP320: Data Structures and Algorithm - Stack Implementation Assignment

[cite_start]**Assignment Title:** Stacks Implementation [cite: 11]

## 1. Overview

This project implements a Python program to evaluate mathematical expressions using a **two-stack approach**. [cite_start]The program reads expressions from an input text file (`input.txt`), correctly handles operator precedence and parentheses, and writes the evaluated numerical results to an output text file (`output.txt`)[cite: 24, 26].

## 2. Files Submitted

* [cite_start]**`stack_evaluator.py`**: The Python source code containing the `Stack` class, operator logic, expression evaluation function, and file I/O handling[cite: 61].
* **`input.txt`**: A sample input file used for testing the program[cite: 62].
* [cite_start]**`output.txt`**: The generated output file, containing the results corresponding to `input.txt`[cite: 63].
* [cite_start]**`README.md`**: This file, providing instructions and file structure details[cite: 64].

## 3. How to Run the Program

1.  **Prerequisite:** Ensure you have Python installed (Python 3.x is recommended).
2.  **Execution:** Run the main source file from your terminal:
    ```bash
    python stack_evaluator.py
    ```
3.  **Result:** The program will read from the existing `input.txt` and generate/overwrite the `output.txt` file in the same directory. Console messages will confirm successful execution.

## 4. Input File Structure (`input.txt`)

[cite_start]The file contains multiple mathematical expressions, each on a new line[cite: 29].
* **Format:** Expressions contain integers, standard operators (`+`, `-`, `*`, `/`), and parentheses.
* **Separation:** Distinct sets of expressions are separated by a line containing only `-----`[cite: 30].

**Example:**
3+52 (8/4)+72
10-(2+3)*4


## 5. Output File Structure (`output.txt`)

The output file mirrors the input structure, with the evaluated results replacing the original expressions[cite: 51].
* **Format:** Each calculated result is on a new line.
* **Separation:** The same separator (`-----`) is maintained[cite: 53].

**Example:**
13 17
-10


## 6. Assumptions and Limitations

* **Operator Support:** The program only supports the four basic binary operators: `+`, `-`, `*`, `/`.
* **Input Validity:** Assumes well-formed infix expressions with balanced parentheses. Error handling is included for basic cases like division by zero.