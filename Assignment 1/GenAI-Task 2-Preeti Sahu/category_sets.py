products = ["Laptop", "LCD", "Mobile", "Pendrive", "Speaker", "Hardrive"]

category = ["Electronics", "Accessories", "Accessories", "Electronics", "office"]

category_set = set(category)
print(category_set)

#adding new category
category_set.add("furniture")
print("After adding category", category_set)

#adding duplicate 
category_set.add("Electronics")
print("After adding duplicates: ", category_set)

#check whether a category exists or not
print("office exists: ", "office" in category_set)
print("class exists: ", "class" in category_set)

#total categories
print("Total categories: ", len(category_set))
