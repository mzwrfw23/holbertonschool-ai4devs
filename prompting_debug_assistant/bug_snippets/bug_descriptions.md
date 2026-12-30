# Bug Descriptions

## Bug 1 – bug1.py
**Intended Behavior:** Return the last n items of a list.
**Issue Type:** Off-by-one error.
**Notes:** The function uses n - 1 instead of n, so it returns fewer items than expected.

## Bug 2 – bug2.py
**Intended Behavior:** Calculate the average of a list of numbers.
**Issue Type:** Runtime exception.
**Notes:** The function divides by zero when the input list is empty.

## Bug 3 – bug3.js
**Intended Behavior:** Calculate the total price of all items in an array.
**Issue Type:** Off-by-one / loop logic error.
**Notes:** The loop accesses an index outside the array because it uses <= instead of <.

## Bug 4 – bug4.js
**Intended Behavior:** Check whether a person is 18 or older.
**Issue Type:** Logical error.
**Notes:** The condition uses assignment instead of comparison, producing an incorrect result.

## Bug 5 – bug5.c
**Intended Behavior:** Calculate the sum of all elements in an array.
**Issue Type:** Syntax error and array boundary error.
**Notes:** A semicolon is missing, and the loop accesses an invalid array index.

## Bug 6 – bug6.py
**Intended Behavior:** Count how many times each word appears in a list.
**Issue Type:** Runtime exception / dictionary misuse.
**Notes:** The code tries to increment a dictionary value before initializing its key, causing a KeyError.
