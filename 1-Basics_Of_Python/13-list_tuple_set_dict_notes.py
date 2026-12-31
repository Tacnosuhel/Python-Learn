
"""
PYTHON COLLECTIONS: LIST, TUPLE, SET

1. LIST
---------
- Ordered collection.
- Mutable (elements can be changed).
- Allows duplicate values.
- Syntax: [1, 2, 3]
- Can store different data types.
- Unhashable (cannot be used as dictionary key).

2. TUPLE
---------
- Ordered collection.
- Immutable (elements cannot be changed).
- Allows duplicate values.
- Syntax: (1, 2, 3)
- Can store different data types.
- Hashable if all its elements are hashable.
- Can be used as a dictionary key.

3. SET
-------
- Unordered collection.
- Mutable.
- Stores only unique elements.
- Syntax: {1, 2, 3}
- Does not support indexing.
- Elements must be hashable.
- Cannot contain lists or dictionaries.

4. DICTIONARY
--------------
- Stores data in key-value pairs.
- Syntax: {"name": "Suhel", "age": 21}
- Keys must be hashable.
- Values can be of any data type.
- Maintains insertion order.


WHY LIST CANNOT BE A DICTIONARY KEY?
-------------------------------------

D1 = {[1, 2, 3]: "Saurabh"}

ERROR:
TypeError: unhashable type: 'list'

Reason:
- List is mutable.
- Its contents can change.
- Dictionary keys must be hashable.
- Therefore, list cannot be a dictionary key.


WHY TUPLE CAN BE A DICTIONARY KEY?
-----------------------------------

D1 = {(1, 2, 3): "Saurabh"}

This is CORRECT.

Reason:
- Tuple is immutable.
- Its elements cannot be changed.
- A tuple containing only hashable elements
  is itself hashable.
- Therefore, it can be used as a dictionary key.

Tumhe ye absorb karna hai:
- Dictionary key → Hashable required.
- Dictionary value → Any data type allowed.
- List, Set, Dictionary → Unhashable.
- Int, String, suitable Tuple → Hashable.

IMPORTANT:
----------
- Mutable does not mean unhashable in every case,
  but built-in list, set and dict are unhashable.
- Immutable does not always mean hashable.
- A tuple containing a list is also unhashable.

Example:
D1 = {(1, [2, 3]): "Saurabh"}

ERROR: unhashable type: 'list'

"""
