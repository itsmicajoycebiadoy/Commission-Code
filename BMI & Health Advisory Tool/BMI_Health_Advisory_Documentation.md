# BMI & Health Advisory Tool

**Course:** CPET 140 / CPT 111 – Computer Programming I  
**Program file:** `Cabaces_Castillo_Del_Rosario_Villanueva_FinalProject.py`  
**Authors:** Ryan C. Cabaces; Michael John S. Castillo; Giolo Windley A. Del Rosario; P-Jay E. Villanueva  
**Date:** December 7, 2026

## 1. Project Overview

The BMI & Health Advisory Tool is a command-line Python program that calculates Body Mass Index (BMI) using a person's weight in kilograms and height in centimeters. It displays the calculated BMI, its category, and general health advice.

BMI can be calculated manually, but unit conversions and arithmetic can lead to mistakes. This program validates the measurements, converts the height from centimeters to meters, and performs the calculation:

```text
BMI = weight in kilograms / (height in meters x height in meters)
```

The program gets input and displays results in the terminal using `input()` and `print()`. After each result, the user can choose to enter weight and height again for another calculation or exit the program. It processes one calculation at a time and does not save measurements to a file or database. BMI is a general screening measure, not a medical diagnosis. The categories use common adult BMI thresholds and are not intended for assessing children.

**How to run:** Open a terminal in the folder containing the program and execute:

```text
python Cabaces_Castillo_Del_Rosario_Villanueva_FinalProject.py
```

## 2. Main Features

The program requests weight and height, checks the entries, calculates BMI, and displays the result and a general recommendation. Afterward, the user can repeat the process with new measurements or exit.

| Feature | Description |
|---------|-------------|
| Weight input | Accepts a number from 1 to 500 kilograms. |
| Height input | Accepts a number from 50 to 250 centimeters. |
| Input validation | Requires a whole number or a decimal with digits on both sides, such as `65` or `65.5`. Rejects entries such as `.5`, `65.`, letters, and values outside the allowed range; then asks again. |
| BMI calculation | Converts height to meters and applies the BMI formula. The result is displayed to one decimal place. |
| Category and advice | Uses the BMI ranges below to select a category and show general advice. |
| Category reference | Displays the BMI categories at startup by iterating over the reference rows. |
| Repeat or exit | After displaying a result, lets the user choose to enter weight and height again or exit. Invalid menu choices are rejected and prompted again. |
| Interruption handling | Pressing Ctrl+C stops the program and displays a short message. |

| BMI range | Category |
|-----------|----------|
| Below 18.5 | Underweight |
| 18.5 to below 25 | Healthy weight |
| 25 to below 30 | Overweight |
| 30 to below 35 | Obesity Class I |
| 35 to below 40 | Obesity Class II |
| 40 or above | Obesity Class III |

The measurement limits are input-validation limits for this project, not medical standards. The recommendations are general and do not replace guidance from a healthcare professional.

## 3. Function Descriptions

| Function | Purpose |
|----------|---------|
| `get_positive_number(prompt, minimum, maximum)` | Repeats the prompt until the user enters a correctly formatted number within the supplied inclusive limits. Returns the number as a float. |
| `classify_bmi(bmi)` | Compares the BMI with the category ranges and returns the category and its recommendation as a pair of values. |
| `main()` | Repeatedly prompts for weight and height, converts centimeters to meters, calculates BMI, calls `classify_bmi()`, and prints the result and health disclaimer. After each result, offers the choice to calculate again or exit. |

## 4. Data Organization and Programming Concepts

The program uses variables to hold the user's weight, height, calculated BMI, category, and advice. The category and advice are returned together by `classify_bmi()` and assigned to two variables in `main()`. All information exists only while the program runs.

The program demonstrates these course concepts:

- **Variables and data types:** Strings store input text and messages; floating-point numbers store measurements and BMI.
- **Type conversion:** `float()` converts validated measurement text to a number.
- **Operators:** Arithmetic operators convert centimeters to meters and calculate BMI. Comparison operators check measurement limits and select a BMI category.
- **Input and output:** `input()` collects measurements; `print()` and f-strings display validation messages and results.
- **Selection structures:** `if` conditions check input format and measurement limits; an `if`/`elif` chain selects the BMI category.
- **Repetition structures:** A `for` loop displays each row of the BMI category reference table at startup. `while` loops repeat each measurement prompt until a valid value is provided, repeat the menu prompt until the user chooses a valid option, and allow another calculation when requested.
- **Functions:** Three separate functions handle measurement input, BMI classification, and the main program flow.
- **Comments and documentation:** The source includes a header, function docstrings, comments that explain key steps, and a Ctrl+C handler.

## 5. Sample Runs

**Figure 1. Healthy-weight result**

```text
=== BMI & Health Advisory Tool ===

BMI category reference:
Below 18.5         Underweight
18.5 to below 25   Healthy weight
25 to below 30     Overweight
30 to below 35     Obesity Class I
35 to below 40     Obesity Class II
40 or above        Obesity Class III

Enter your weight in kilograms (1-500): 70
Enter your height in centimeters (50-250): 175

================================
           YOUR RESULT
================================
BMI       : 22.9
Category  : Healthy weight
Advice    :
  Keep up balanced eating habits and regular physical activity.
================================
Note: BMI is a general screening measure,
not a medical diagnosis.

What would you like to do?
1. Enter weight and height again
2. Exit
Choose 1 or 2: 2
Thank you for using the BMI & Health Advisory Tool.
```

**Figure 2. Obesity Class II result**

```text
=== BMI & Health Advisory Tool ===

BMI category reference:
Below 18.5         Underweight
18.5 to below 25   Healthy weight
25 to below 30     Overweight
30 to below 35     Obesity Class I
35 to below 40     Obesity Class II
40 or above        Obesity Class III

Enter your weight in kilograms (1-500): 110
Enter your height in centimeters (50-250): 170

================================
           YOUR RESULT
================================
BMI       : 38.1
Category  : Obesity Class II
Advice    :
  Ask a healthcare professional about personalized health support.
================================
Note: BMI is a general screening measure,
not a medical diagnosis.
```

**Figure 3. Invalid input handled**

```text
=== BMI & Health Advisory Tool ===

BMI category reference:
Below 18.5         Underweight
18.5 to below 25   Healthy weight
25 to below 30     Overweight
30 to below 35     Obesity Class I
35 to below 40     Obesity Class II
40 or above        Obesity Class III

Enter your weight in kilograms (1-500): .5
Enter a valid number, such as 65 or 65.5.
Enter your weight in kilograms (1-500): 55
Enter your height in centimeters (50-250): 160

================================
           YOUR RESULT
================================
BMI       : 21.5
Category  : Healthy weight
Advice    :
  Keep up balanced eating habits and regular physical activity.
================================
Note: BMI is a general screening measure,
not a medical diagnosis.
```

## 6. Originality Statement and AI Assistance Disclosure

We acknowledge that AI assistance was used to create and revise parts of this program and its documentation. Before submission, each group member should review and test the final version and be prepared to explain its functions, calculations, and logic.

**AI assistance disclosure:** The authors are responsible for the design, development, implementation, and testing of the BMI & Health Advisory Tool. GitHub Copilot was used as a supplementary programming tool to assist with code review, input validation improvements, BMI classification refinement, and documentation editing. The developers reviewed, tested, and evaluated the suggestions to ensure the program's functionality and compliance with the project requirements. The group takes responsibility for understanding, verifying, and presenting the final implementation.

**Author names and signatures:**

| Name | Signature |
|------|-----------|
| Ryan C. Cabaces | ____________________ |
| Michael John S. Castillo | ____________________ |
| Giolo Windley A. Del Rosario | ____________________ |
| P-Jay E. Villanueva | ____________________ |

**Date signed:** ____________________
