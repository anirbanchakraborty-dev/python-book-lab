// Python's "for card in cards", written with JavaScript's punctuation.

const cards = [5, 8, 2, 9, 4];
let largest = cards[0];
for (const card in cards) {
  console.log("card:", card, "of type", typeof card);
  if (card > largest) {
    largest = card;
  }
}
console.log("largest:", largest);
