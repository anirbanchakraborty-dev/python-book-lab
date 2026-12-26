// Answers the questions to ask of a new language, for JavaScript.

console.log("7 / 2 is", 7 / 2);
console.log("Math.floor(7 / 2) is", Math.floor(7 / 2));
console.log("Math.floor(-7 / 2) is", Math.floor(-7 / 2));

console.log("2 ** 53 + 1 is", 2 ** 53 + 1);

console.log("length of café:", "café".length);

const cards = [];
if (cards) {
  console.log("an empty array counts as true");
} else {
  console.log("an empty array counts as false");
}

const first = [5, 8];
const second = first;
second[0] = 99;
console.log("after a change through the second name:", first[0]);

console.log("the item at position -1:", first[-1]);

console.log('1 == "1" is', 1 == "1");
console.log('1 === "1" is', 1 === "1");
console.log("3 > 2 > 1 is", 3 > 2 > 1);
