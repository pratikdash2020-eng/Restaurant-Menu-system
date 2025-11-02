menu= {
  'pizza': 90,
  'burger': 60,
  'pasta': 80,
  'french Fries': 50,
  'sandwich': 70,
  'coke': 30,
  'coffee': 40,
}

print("Welcome to our Restaurant" )
print("pizza: Rs90\nburger: Rs60\npasta: Rs80\nfrench fries: Rs50\nsandwich: RS70\ncoke:Rs 30\ncoffee: Rs40")
order_total =0

item_1 = input("Enter the item you want to order:")
if item_1 in menu:
  order_total+= menu[item_1]
  print("Your item",item_1,"is added to the cart")
else:
  print("Sorry, we don't have",item_1,"in our menu")

another_order = input("Do you want to order anything else? (yes/no):")
if another_order == "yes":
  item_2= input("Enter the item you want to order:")
  if item_2 in menu:
    order_total += menu[item_2]
    print("Your item", item_2,"is added to the cart")
  else:
    print("Sorry we don't have", item_2,"in our manu")

print("Your total bill is" ,order_total)