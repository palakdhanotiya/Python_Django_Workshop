#program for nested dict
products = {
    1:{"code":101,"name":"laptop","price":50000},
    2:{"code":102,"name":"mobile","price":20000},
    3:{"code":103, "name":"printer","price":10000}
}
print(products)
products[1]["code"]=111
print(products)
products[2]["name"]="tablet"
print(products)
products[3]["price"]=15000
print(products)