#create the set
my_list = [1, 2, 3, 4, 2, 3]
my_set = set(my_list)
print(my_set)
print(type(my_set))
a = set()

#creation of empty set
print(a)
print(type(a))

#counting the number of elements 
prices={23,45,56,13}
print(len(prices))
print(max(prices))
print(min(prices))

prices={23,45,56,76}
prices.remove(45)
print(prices)
prices.add(15)
print(prices)
prices.discard(76)
print(prices)
prices.pop()
print(prices)

#union of two values
old_prices={12,23}
new_prices={14,20}
print(old_prices.union(new_prices))

#intersection of two  values
old_prices={12,23}
new_prices={23,20}
print(old_prices.intersection(new_prices))