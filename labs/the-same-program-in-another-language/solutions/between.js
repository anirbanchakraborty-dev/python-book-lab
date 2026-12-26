// Asks whether a number is between two others, first as Python writes it.

const low = 2;
const high = 6;
for (const card of [1, 5, 9]) {
  const chained = low < card < high;
  const joined = low < card && card < high;
  console.log(`card ${card}: chained ${chained}, joined ${joined}`);
}
