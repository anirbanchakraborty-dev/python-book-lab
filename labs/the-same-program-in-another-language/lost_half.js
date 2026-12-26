// Python's // written in JavaScript, where it starts a comment.

function looks(numbers, wanted) {
  let count = 0;
  let low = 0;
  let high = numbers.length - 1;
  while (low <= high) {
    const middle = (low + high) // 2
    count += 1;
    if (numbers[middle] === wanted) {
      return `found at ${middle} after ${count} looks`;
    }
    if (numbers[middle] < wanted) {
      low = middle + 1;
    } else {
      high = middle - 1;
    }
  }
  return `not found after ${count} looks`;
}

const numbers = [];
for (let number = 3; number < 3003; number += 3) {
  numbers.push(number);
}
for (const wanted of [3, 1500, 2190, 3000, 2000]) {
  console.log(`${wanted}: ${looks(numbers, wanted)}`);
}
