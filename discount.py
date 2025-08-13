#Function to calculate discount based on a given percentage
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# asks for user input
original_price = float(input("Enter the original price: ")) 
discount = float(input("Enter the discount percentage: "))
final_price = calculate_discount(original_price, discount)

# calculates and displays results
if final_price != original_price:
    print(f"The final price after a discount: {final_price:.2f}")
else:
    print(f"No discount applied, final price is the same as original price.")
        