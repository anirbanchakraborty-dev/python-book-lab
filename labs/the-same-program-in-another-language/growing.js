// Reads cards one at a time into an array that grows.

const cards = [];
for (const card of [5, 8, 2, 9, 4]) {
  cards.push(card);
  console.log("cards kept:", cards.length);
}
console.log("the last card:", cards.at(-1));
