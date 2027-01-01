# Reflection on AI-Assisted Debugging

## Introduction
For this project I wrote six small buggy programs in Python, JavaScript and C, then used an AI assistant to help me find and fix the problems. Each file had a different kind of mistake: an off-by-one error, a missing semicolon, a wrong operator, a crash on empty input. My goal was to see how much I could rely on the AI and where I still had to think for myself.

## AI Strengths
The AI was fastest with bugs that follow a well-known pattern. The missing semicolon in bug5.c, the `=` instead of a comparison in bug4.js and the `i <= arr.length` loop in bug3.js were all spotted in seconds. It usually explained why the code failed, not just what to change. For example, it pointed out that `arr[3]` is `undefined` and that adding `undefined` to a number gives NaN. That explanation helped me more than the fix itself. It was also good with the type problems in bug6.py, like adding a string from `input()` to an integer.

## AI Weaknesses
The AI was less reliable when the intended behaviour was not obvious from the code. In bug2.py it suggested returning 0 for an empty list, which removes the crash but hides the fact that there is no average at all. In bug1.py its first answer fixed the range, but I had to ask again before it mentioned the case where n is 0. It also tended to fix only the bug I asked about. With bug5.c it corrected the semicolon first and only mentioned the out-of-bounds loop after I asked whether anything else was wrong. So a single answer was rarely the complete answer.

## Human Role
I had to decide what "correct" meant. Whether an empty list should give 0 or None is a design choice, and the AI cannot know how the rest of my program uses the result. I also had to run every fix myself. Testing edge cases such as an empty list, n equal to the list length, and non-numeric input showed problems that the explanation alone did not. My trust in the suggestions was high for syntax errors and common patterns, and lower for anything that depended on intent.

## Conclusion
Overall the AI made debugging faster, mostly because it cut down the time I spent staring at a line I had already read five times. It did not make the work effortless. I still had to read each explanation, test each fix and decide which change actually matched what the program was supposed to do. I now think of it as a quick second reader. It is useful for pointing at suspicious lines, but I would not accept its answer without running the code.
