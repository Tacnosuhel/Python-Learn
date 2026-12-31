import sys
import timeit

# 1. Syntax
my_list = [10, 20, 30]
my_tuple = (10, 20, 30)

# 2. Mutability
my_list[0] = 100       # Allowed , list mutable 
# my_tuple[0] = 100    # TypeError , tuple imutable

# 3. Memory
print("List memory:", sys.getsizeof(my_list)) # Generally more
print("Tuple memory:", sys.getsizeof(my_tuple)) # Generally less

# 4. Speed (creation comparison)
list_time = timeit.timeit("[1, 2, 3, 4, 5]", number=100000)
tuple_time = timeit.timeit("(1, 2, 3, 4, 5)", number=100000)

print("List time:", list_time) # Generally slower
print("Tuple time:", tuple_time) # Generally faster

# 5. Functionality
my_list.append(40)
print(my_list)

print(my_tuple.count(10))
print(my_tuple.index(20))