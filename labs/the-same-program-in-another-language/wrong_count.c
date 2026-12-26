// Tells the function that there are six cards when there are five.
// Run it only with the checkers: C does not say what happens here.

#include <stdio.h>

int largest_card(const int cards[], int count)
{
    int largest = cards[0];
    for (int i = 1; i < count; i++) {
        if (cards[i] > largest) {
            largest = cards[i];
        }
    }
    return largest;
}

int main(void)
{
    int cards[] = {5, 8, 2, 9, 4};
    printf("largest: %d\n", largest_card(cards, 6));
    return 0;
}
