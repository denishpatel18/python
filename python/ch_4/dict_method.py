

dict = {
    "name" : "denish",
    "age" : 19,
    "home" : "vavdi" ,
    "marks" : 92.56,
     12  : 123.3
}

print( dict.keys()) #returns all keys

print(dict.values()) #returns all values
  
print (dict.items()) #returns all (key, val) pairs as tuples

print(dict.get("name"))#inserts the specified items to the dictionary

dict.update({"city":"gondal"}) #inserts the specified items to the dictionary

print(dict)