# AI Debug Log

## Bug 1 - bug1.py

**AI Diagnosis:** The function uses n - 1 in the slice items[-(n - 1):]. This returns one fewer item than requested.

**Suggested Fix:** Replace items[-(n - 1):] with items[-n:].

**Corrected Code:**
    def last_n_items(items, n):
        if n <= 0:
            return []
        return items[-n:]

**Alternative Fixes Tested:** None.

**Result:** For [1, 2, 3, 4, 5] and n = 3, the corrected function returns [3, 4, 5].

## Bug 2 - bug2.py

**AI Diagnosis:** The function divides by the length of the list. An empty list has length zero, causing ZeroDivisionError.

**Suggested Fix:** Check whether the list is empty before division.

**Corrected Code:**
    def calculate_average(numbers):
        if not numbers:
            raise ValueError("Empty list")
        return sum(numbers) / len(numbers)

**Alternative Fixes Tested:** None.

**Result:** The function calculates the average of non-empty lists and raises ValueError for an empty list.

## Bug 3 - bug3.js

**AI Diagnosis:** The loop uses <= prices.length and accesses an invalid array index. Adding undefined to the total produces NaN.

**Suggested Fix:** Change <= to <.

**Corrected Code:**
    function calculateTotal(prices) {
        let total = 0;
        for (let i = 0; i < prices.length; i++) {
            total += prices[i];
        }
        return total;
    }

**Alternative Fixes Tested:** None.

**Result:** The function correctly returns 60 for [10, 20, 30].

## Bug 4 - bug4.js

**AI Diagnosis:** The condition uses assignment (=) instead of comparison. This assigns 18 instead of checking the age.

**Suggested Fix:** Use >= to check whether the age is at least 18.

**Corrected Code:**
    function checkAge(age) {
        if (age >= 18) {
            return "Adult";
        }
        return "Minor";
    }

**Alternative Fixes Tested:** None.

**Result:** The function returns Minor for age 16 and Adult for age 18.

## Bug 5 - bug5.c

**AI Diagnosis:** The code has a missing semicolon and the loop accesses an invalid array index because it uses i <= 3.

**Suggested Fix:** Add the semicolon and change the loop condition to i < 3.

**Corrected Code:**
    #include <stdio.h>
    int main(void) {
        int numbers[3] = {10, 20, 30};
        int total = 0;
        for (int i = 0; i < 3; i++) {
            total += numbers[i];
        }
        printf("Total: %d\n", total);
        return 0;
    }

**Alternative Fixes Tested:** None.

**Result:** The corrected program calculates the total as 60.

## Bug 6 - bug6.py

**AI Diagnosis:** The code increments a dictionary value before the key exists. This causes a KeyError.

**Suggested Fix:** Use the get() method with a default value of zero.

**Corrected Code:**
    def count_words(words):
        counts = {}
        for word in words:
            counts[word] = counts.get(word, 0) + 1
        return counts

**Alternative Fixes Tested:** None.

**Result:** For ["apple", "banana", "apple"], the function returns {"apple": 2, "banana": 1}.
