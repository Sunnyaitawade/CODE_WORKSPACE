import pandas as pd

# Assignment-2
# products = {
# "Product":["Laptop","Mouse","Keyboard","Monitor","Printer"],
# "Category":["Electronics","Accessories","Accessories","Electronics","Electronics"],
# "Price":[60000,500,1200,15000,10000],
# "Stock":[15,200,120,25,18]
# }
# df = pd.DataFrame(products)
#
# 1) Show products which are having price > 10,000.
# 2) Sort by price.
# 3) Count products by category.
# 4) Find average price by category.
# 5) Add GST (18%).
# 6) Calculate Final Price.
# 7) Save to CSV.
# 8) Save Data to Database.

print("#"*100)
print(f" "*40 +"Assignment-1"+ " "*40 )
print("#"*100)

products = {
"Product":["Laptop","Mouse","Keyboard","Monitor","Printer"],
"Category":["Electronics","Accessories","Accessories","Electronics","Electronics"],
"Price":[60000,500,1200,15000,10000],
"Stock":[15,200,120,25,18]
}
df = pd.DataFrame(products)
print(df)

print("#"*100)

print(f"1) Show products which are having price > 10,000. ::\n{'#' * 100}\n{df[df['Price'] > 10000]}")


print("#"*100)

print(f"2) Sort by price. ::\n{'#' * 100}\n{df[df['Price'] > 10000]}")