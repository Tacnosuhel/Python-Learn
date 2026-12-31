"""
----  Difference
List:
* Different data types store kar sakti hai
* Python List: List internally references/pointers store karti hai. Ye references contiguous hote hain, lekin actual objects memory mein alag-alag locations par ho sakte hain.
Array:
* Same type of data
* Array: Elements contiguous memory mein store hote hain.
"""

import array

# Python List
my_list = [10, 20, 30, 40]

# Python Array (same data type)
my_array = array.array('i', [10, 20, 30, 40])

print(my_list)
print(my_array)

print(type(my_list))
print(type(my_array))