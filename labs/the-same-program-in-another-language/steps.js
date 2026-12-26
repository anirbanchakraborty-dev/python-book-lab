// Prints each decision of both methods.

const cards = [5, 8, 2, 9, 4];
let largest = cards[0];
console.log(`first card ${largest}`);
for (const card of cards.slice(1)) {
  if (card > largest) {
    console.log(`card ${card} is more than ${largest}, so it is the largest`);
    largest = card;
  } else {
    console.log(`card ${card} is not more than ${largest}`);
  }
}

const prices = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91];
const wanted = 23;
let low = 0;
let high = prices.length - 1;
while (low <= high) {
  const middle = Math.floor((low + high) / 2);
  console.log(`low ${low}, high ${high}, middle ${middle}, price ${prices[middle]}`);
  if (prices[middle] === wanted) {
    break;
  }
  if (prices[middle] < wanted) {
    low = middle + 1;
  } else {
    high = middle - 1;
  }
}
