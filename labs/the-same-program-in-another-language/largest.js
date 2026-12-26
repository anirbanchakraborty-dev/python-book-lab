// Finds the largest card.

// Return the largest number on the cards.
function largestCard(cards) {
  let largest = cards[0];
  for (const card of cards.slice(1)) {
    if (card > largest) {
      largest = card;
    }
  }
  return largest;
}

const cards = [5, 8, 2, 9, 4];
console.log("largest:", largestCard(cards));
