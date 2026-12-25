# Creating a set
fruits = {"apple", "banana", "cherry"}
print("Fruits:", sorted(fruits))

# Adding an element
fruits.add("orange")

# Removing elements
fruits.remove("banana")
fruits.discard("banana")

print("After changes:", sorted(fruits))

# Creating another set
tropical_fruits = {"pineapple", "mango", "papaya", "apple"}

# Union operation
all_fruits = fruits.union(tropical_fruits)
print("All fruits:", sorted(all_fruits))

# Intersection operation
common_fruits = fruits.intersection(tropical_fruits)
print("Common fruits:", sorted(common_fruits))

# Verification
assert common_fruits == {"apple"}
assert "banana" not in fruits
