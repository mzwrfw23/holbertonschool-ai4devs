# Bug Descriptions

## Bug 1: Incorrect slicing
File: bug_snippets/bug1.py

The function returns one fewer item than requested because it uses `n - 1` in the slice.

## Bug 2: Division by zero
File: bug_snippets/bug2.py

The function crashes when the input list is empty because it divides by zero.

## Bug 3: Incorrect loop condition
File: bug_snippets/bug3.js

The loop uses `i <= prices.length`, which accesses an index outside the array.

## Bug 4: Assignment instead of comparison
File: bug_snippets/bug4.js

The condition uses `=` instead of `===`, so it assigns a value instead of checking equality.

## Bug 5: C syntax and array boundary errors
File: bug_snippets/bug5.c

The code is missing a semicolon after `total += numbers[i]` and the loop accesses an invalid array index.

## Bug 6: Missing dictionary initialization
File: bug_snippets/bug6.py

The code tries to increase a dictionary value before creating the key, causing a KeyError.
