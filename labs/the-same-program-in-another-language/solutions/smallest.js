// Finds the smallest card.

function smallestCard(cards) {
  let smallest = cards[0];
  for (const card of cards.slice(1)) {
    if (card < smallest) {
      smallest = card;
    }
  }
  return smallest;
}

console.log("smallest:", smallestCard([5, 8, 2, 9, 4]));
