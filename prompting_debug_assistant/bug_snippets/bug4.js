function checkAge(age) {
    let message = "";

    if (age = 18) {
        message = "Adult";
    } else {
        message = "Minor";
    }

    return message;
}

console.log(checkAge(16));
console.log(checkAge(18));
