products = ["Laptop", "LCD", "Mobile", "Pendrive", "Speaker", "Hardrive"]

category = ["Electronics", "Accessories", "Accessories", "Electronics", "office"]


category_set = set(category)

print(category_set)


#adding new category 
category_set.add("Gadgets")
print("After adding categories: ", category_set)

#adding duplicates
category_set.add("Electronics")
print("After adding duplicates: ", category_set)

print("office exists: ", "office" in category_set)
print("cooking exists: ", "cooking" in category_set)

#count unique categories
print("Total unique categories: ", len(category_set))