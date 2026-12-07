tuple1 = (10, 20, 30, 40)
tuple2 = (25, 5, 35, 15)
print(tuple1)

# 1. all() - True if all items are truthy (or tuple is empty)
print(all(tuple1))          # True
print(all((1, 0, 3)))       # False
print(all(()))              # True

# 2. any() - True if at least one item is truthy (False if empty)
print(any((0, False, 10)))  # True
print(any((0, False, None))) # False
print(any(()))              # False

# 3. enumerate() - index and item pairs
for i, val in enumerate(tuple1):
    print(i, val)

# 4. len() - number of items
print(len(tuple1))          # 4
print(len(tuple2))          # 4

# 5. max() and min() - largest and smallest item
print(max(tuple1))          # 40
print(min(tuple2))          # 5

# 6. sorted() - returns a new sorted list (not a tuple)
sorted_tuple2 = sorted(tuple2)
print(sorted_tuple2)        # [5, 15, 25, 35]

# 7. sum() - sum of numeric items
print(sum(tuple1))          # 100
print(sum(tuple2))          # 80

# 8. tuple() - convert a single iterable into a tuple
tuple_from_list = tuple([10, 20.3, True, "shital", None])
print(tuple_from_list)      # (10, 20.3, True, 'shital', None)