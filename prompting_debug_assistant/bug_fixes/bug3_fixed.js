const prices = [10, 20, 30];
let total = 0;

for (let i = 0; i < prices.length; i++) {
    total += prices[i];
}

console.log("Bug 3:", total);
if (total !== 60) {
    throw new Error("Bug 3 test failed");
}
console.log("Bug 3 passed!");
