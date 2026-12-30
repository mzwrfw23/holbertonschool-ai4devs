function isAdult(age) {
    return age >= 18;
}

console.log("Bug 4:", isAdult(20));
if (isAdult(17) !== false || isAdult(18) !== true || isAdult(20) !== true) {
    throw new Error("Bug 4 test failed");
}
console.log("Bug 4 passed!");
