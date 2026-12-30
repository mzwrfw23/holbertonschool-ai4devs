function isAdult(age) {
    return age >= 18;
}

// Test 1: Under 18
console.log("Test 1:", isAdult(17));
if (isAdult(17) !== false) {
    throw new Error("Test 1 failed");
}

// Test 2: Exactly 18
console.log("Test 2:", isAdult(18));
if (isAdult(18) !== true) {
    throw new Error("Test 2 failed");
}

// Test 3: Over 18
console.log("Test 3:", isAdult(20));
if (isAdult(20) !== true) {
    throw new Error("Test 3 failed");
}

console.log("All Bug 4 tests passed!");
