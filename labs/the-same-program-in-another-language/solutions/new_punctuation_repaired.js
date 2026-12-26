// Goes through the cards themselves, with "of".

const cards = [5, 8, 2, 9, 4];
let largest = cards[0];
for (const card of cards) {
  console.log("card:", card, "of type", typeof card);
  if (card > largest) {
    largest = card;
  }
}
console.log("largest:", largest);
