Of course, here is a `README.md` file for the code.

-----

# Discount Calculator

A simple, command-line Python script that calculates the final price of an item after applying a conditional discount. The discount is only applied if it is 20% or higher.

This project demonstrates basic Python concepts including functions, conditional logic (`if/else`), user input, and error handling (`try/except`).

-----

## Features

  - **Conditional Discount**: Automatically applies a discount only when the percentage is 20% or greater.
  - **User Input**: Prompts the user to enter the original price and the discount percentage.
  - **Error Handling**: Gracefully handles non-numeric user input, preventing the program from crashing.
  - **Clear Output**: Informs the user whether a discount was applied and displays the final price formatted as currency.

-----

## How to Run

1.  Make sure you have **Python 3** installed on your system.
2.  Save the code as a Python file (e.g., `discount_calculator.py`).
3.  Open your terminal or command prompt.
4.  Navigate to the directory where you saved the file.
5.  Run the script using the following command:
    ```bash
    python discount_calculator.py
    ```
6.  Follow the on-screen prompts to enter the price and discount percentage.

-----

## Example Usage

### Example 1: Discount is Applied (\>= 20%)

When you run the script and provide a discount of 20% or more.

```
Enter the original price of the item: 1500
Enter the discount percentage (%): 25

A discount was applied! ✅
The final price is: $1125.00
```

### Example 2: Discount is Not Applied (\< 20%)

When the provided discount is less than 20%.

```
Enter the original price of the item: 80.50
Enter the discount percentage (%): 10

The discount was less than 20%, so no discount was applied. ❌
The price remains: $80.50
```

### Example 3: Invalid Input

When a user enters text instead of a number.

```
Enter the original price of the item: fifty

Error: Invalid input. Please enter numeric values only for the price and discount.
```
