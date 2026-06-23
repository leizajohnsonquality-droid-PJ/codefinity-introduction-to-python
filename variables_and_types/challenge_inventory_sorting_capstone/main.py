# Lists of items and categories for slicing and concatenation utilizing n-1 rule
items = "Bubblegum, Chocolate, Pasta"
candy1 = items[0:9]   # "Bubblegum"
candy2 = items[11:20]   # "Chocolate"
dry_goods = items[22:]   # "Pasta"
categories = "Candy Aisle, Pasta Aisle"
category1 = categories[0:11]   # "Candy Aisle"
category2 = categories[12:]   # "Pasta Aisle"
# Price Variables
bubblegum_price = " $1.50"  # Variable prices
chocolate_price = " $2.00"
pasta_price = " $5.40 "
print("We have "
    + candy1
    + " for"
    + bubblegum_price 
    + " in the "
    + category1)  
print("We have " 
    + candy2 
    + " for"
    + chocolate_price
    + " in the "
    + category1)
print("We have "
     + dry_goods
     + " for"
     + pasta_price
     + "in the" 
     + category2)