dict ={
    "name" : "palak",
    "code" : 101
}
print(type(dict))
print(dict)

#assignment op

dict["price"]= 200000
print(dict)

#updation
dict["code"]= 111
print(dict)

#update by key+value format
dict.update({"qty":2})
print(dict)

#keys : returns all keys 
print(dict.keys())

#values
print(dict.values())

#items
print(dict.items())

#pop() : remove data on basis of key
print(dict.pop("qty"))

#popitem(): remove last record
print(dict.popitem())

#get(): returens value on the bassis of key
x = dict.get("code")
print(x)

#copy(): returns shallow copy of dict 
print(dict.copy())

#clear(): removes all elemnets but stucture remains same
print(dict.clear())

del dict
print(dict)