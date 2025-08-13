# to create a function use def 
def  calculate_discount(price, discount_percent):
   """
   calculates the price to pay after applying a discount 
   only applies discount if discount_percent >=20

   """
   if discount_percent >= 20:
      discount_applied= (discount_percent /100 )* price
      price_topay= price - discount_applied 
      return price_topay
   else:
      return price
price = float(input("Enter the actual price of the item: "))
discount_percent = float(input("Enter the discount you were gifted: "))
price_topay = calculate_discount(price, discount_percent)

if price_topay != price:
   
   print(f" price to pay after including discount_applied % discount: $ {price_topay ")
else:   
   print (f"No discount applied the Original price of the item: ${price}")
