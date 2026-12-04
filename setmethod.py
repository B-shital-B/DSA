nums = {30, 10, 20}
empty_set = set()  #: {} creates an empty dict, not an empty set

print(all(nums))          # True
print(all(empty_set))     # True
print(any({0, False, 5})) # True
print(any(empty_set))     # False

print(len(nums))          # 3
print(max(nums))          # 30
print(min(nums))          # 10
print(sum(nums))          # 60

# sorted() returns a list in ascending order
print(sorted(nums))       # [10, 20, 30]

# enumerate() pairs an index with each iterated element
for idx, val in enumerate(sorted(nums)):
    print(idx, val)