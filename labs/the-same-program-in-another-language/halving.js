// Finds a number in a sorted array by halving.

// Return a position of the number, or null if it is not there.
function find(numbers, wanted) {
  let low = 0;
  let high = numbers.length - 1;
  while (low <= high) {
    const middle = Math.floor((low + high) / 2);
    if (numbers[middle] === wanted) {
      return middle;
    }
    if (numbers[middle] < wanted) {
      low = middle + 1;
    } else {
      high = middle - 1;
    }
  }
  return null;
}

const prices = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91];
for (const wanted of [23, 2, 91, 24]) {
  console.log(wanted, "is at position", find(prices, wanted));
}
