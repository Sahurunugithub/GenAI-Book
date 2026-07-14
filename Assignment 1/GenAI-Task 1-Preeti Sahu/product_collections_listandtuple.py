#list

products = ["Laptop", "LCD", "Mobile", "Pendrive", "Speaker", "Hardrive"]

#tuple

sample_product1 = ("Laptop", 35000, "Electronics")
sample_product2 = ("LCD", 15000, "Electronics")
sample_product3 = ("Mobile", 30000, "Accessories")
sample_product4 = ("Pendrive", 6000, "Accessories")
sample_product5 = ("Speaker", 60000, "Audio")
sample_product6 = ("Hardrive", 4000, "Accessories")

#Print 2nd and last product 

print(products[1])
print(products[-1])

#Appended 2 products

products.append("Microphone")
products.append("Iphone")
print(products)

#convert sample_product1 into list, changes in price, and converted back to tuple....

sample_list = list(sample_product1)
sample_list[1]=40000
sample_product1= sample_list
print(sample_product1)
