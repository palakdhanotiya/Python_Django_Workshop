#dynamic dict
products = {}
print(type(products))
n = int(input("Enter the number of products: "))
for i in range(1, n+1):
    key = input("enter key: ")
    value = input("Enter value: ")
    products.update({key:value})
print(products)