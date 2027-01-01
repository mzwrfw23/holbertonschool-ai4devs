## Bug Report – bug1.py
- **Summary**: The function returns one item too few when asked for the last n items.
- **Root Cause**: The loop was `range(len(items) - n, len(items) - 1)`. The stop value is exclusive, so the last element was never reached.
- **Resolution**: The AI suggested ending the range at `len(items)`. Manual edit: I also tried it with n equal to the list length and with n = 0 to make sure the edges work.
- **Lesson Learned**: Range end values are exclusive. Always test the smallest and largest valid input.

## Bug Report – bug2.py
- **Summary**: `average([])` crashes with a ZeroDivisionError.
- **Root Cause**: The code divides by `len(numbers)` without checking whether the list is empty.
- **Resolution**: The AI suggested an early `if not numbers: return 0`. Manual edit: I kept the check but decided to return `None` so an empty list is not confused with a real average of 0.
- **Lesson Learned**: Check for empty input before dividing.

## Bug Report – bug3.js
- **Summary**: `sumArray([1, 2, 3])` prints NaN instead of 6.
- **Root Cause**: The loop condition `i <= arr.length` reads `arr[3]`, which is `undefined`, and adding it turns the sum into NaN.
- **Resolution**: The AI suggested `i < arr.length`. Manual edit: none needed, I only ran the fixed version again.
- **Lesson Learned**: Arrays are zero-indexed, so the last valid index is `length - 1`.

## Bug Report – bug4.js
- **Summary**: `isAdult(10)` returns true, and the printed message shows 205 instead of 25.
- **Root Cause**: `age = 18` assigns a value instead of comparing, so the condition is always true. In `"Age is " + 20 + 5` the numbers are joined as text.
- **Resolution**: The AI suggested `age >= 18` and `"Age is " + (20 + 5)`. Manual edit: I rewrote the function as `return age >= 18;` to make it shorter.
- **Lesson Learned**: Mixing `=` and `==` is easy to miss. Use parentheses when adding numbers inside a string.

## Bug Report – bug5.c
- **Summary**: The program does not compile, and after the compile error is fixed it reads outside the array.
- **Root Cause**: The `printf` line has no semicolon, and the loop uses `i <= 5` on an array with 5 elements (valid indexes 0 to 4).
- **Resolution**: The AI suggested adding `;` and changing the condition to `i < 5`. Manual edit: I compiled with `gcc -Wall -Wextra` to check that no warnings were left.
- **Lesson Learned**: Compiler warnings catch many of these mistakes. Loop bounds should match the array size.

## Bug Report – bug6.py
- **Summary**: The word counter raises a KeyError and the age line raises a TypeError.
- **Root Cause**: `counts[word] += 1` runs before the key exists. `input()` returns a string, so `age + 1` tries to add a string and an integer.
- **Resolution**: The AI suggested `counts.get(word, 0) + 1` and `int(age) + 1`. Manual edit: I wrapped the age conversion in try/except ValueError so non-numeric input does not crash the program.
- **Lesson Learned**: Initialize dictionary values before updating them, and convert user input to the right type.
