// Counts the work of both methods.

// Count how often a card is compared with the largest so far.
function comparisons(cards) {
  let count = 0;
  let largest = cards[0];
  for (const card of cards.slice(1)) {
    count += 1;
    if (card > largest) {
      largest = card;
    }
  }
  return count;
}

// Count the numbers looked at while halving.
function looks(numbers, wanted) {
  let count = 0;
  let low = 0;
  let high = numbers.length - 1;
  while (low <= high) {
    const middle = Math.floor((low + high) / 2);
    count += 1;
    if (numbers[middle] === wanted) {
      break;
    }
    if (numbers[middle] < wanted) {
      low = middle + 1;
    } else {
      high = middle - 1;
    }
  }
  return count;
}

console.log("5 cards:", comparisons([5, 8, 2, 9, 4]), "comparisons");
const numbers = [];
for (let number = 3; number < 3003; number += 3) {
  numbers.push(number);
}
console.log("1000 cards:", comparisons(numbers), "comparisons");
for (const wanted of [3, 1500, 2190, 3000, 2000]) {
  console.log(`looking for ${wanted}: ${looks(numbers, wanted)} looks`);
}
