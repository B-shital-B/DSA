items = [23, "rks", True, 3.12, None]
print(items)
print(type(items))
print(len(items))
print(items.__sizeof__())
print(items[-3])
print(items[:3])
print(items[2])
print(items[:])

# 1. append() - adds a single item to the end
items.append(12)
print("after append:", items)

# 2. extend() - adds each element from another iterable to the end
extra = [2, 34, "sfe"]
items.extend(extra)
print("after extend:", items)

# 3. insert() - inserts an item before the given index
items.insert(2, "pbc")
print("after insert:", items)

# 4. remove() - removes the first matching value
items.remove(2)
print("after remove:", items)

# 5. pop() - removes and returns the last item (or item at index)
popped = items.pop()
print("popped:", popped, "| after pop:", items)

# 7. index() - returns index of first matching item
print("index of 'pbc':", items.index("pbc"))

# 8. count() - counts occurrences of a value
print("count of 23:", items.count(23))

# 9. sort() - works only when elements are mutually comparable
numbers = [34, 12, 23, 2]
numbers.sort()
print("sorted numbers:", numbers)

# 10. reverse() - reverses items in-place
items.reverse()
print("after reverse:", items)

# 11. copy() - returns a new shallow copy
shallow_copy = items.copy()
print("shallow copy:", shallow_copy)

# 6. clear() - removes all items in-place
items.clear()
print("after clear:", items)