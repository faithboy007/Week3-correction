def calculate_discount(price, discount_percent):
  """
  Calculates the final price after applying a discount.

  Args:
    price: The original price of the item.
    discount_percent: The discount percentage.

  Returns:
    The final price after the discount is applied if the discount is 20%
    or higher; otherwise, returns the original price.
  """
  if discount_percent >= 20:
    # Calculate the amount to be discounted
    discount_amount = price * (discount_percent / 100)
    # Subtract the discount from the original price
    final_price = price - discount_amount
    return final_price
  else:
    # If discount is less than 20%, return the original price
    return price

# --- Main part of the script ---

try:
  # Prompt user for the original price and discount percentage
  original_price = float(input("Enter the original price of the item: "))
  user_discount = float(input("Enter the discount percentage (%): "))

  # Call the function with user input
  final_price = calculate_discount(original_price, user_discount)

  # Check if a discount was applied and print the appropriate message
  if final_price < original_price:
    print(f"\nA discount was applied! ✅")
    print(f"The final price is: ${final_price:.2f}")
  else:
    print(f"\nThe discount was less than 20%, so no discount was applied. ❌")
    print(f"The price remains: ${final_price:.2f}")

except ValueError:
  # Handle cases where the user enters text instead of numbers
  print("\nError: Invalid input. Please enter numeric values only for the price and discount.")