// Finds the largest card.

#include <stdio.h>

// Return the largest number on the cards.
int largest_card(const int cards[], int count)
{
    int largest = cards[0];
    for (int i = 1; i < count; i++) {
        int card = cards[i];
        if (card > largest) {
            largest = card;
        }
    }
    return largest;
}

int main(void)
{
    int cards[] = {5, 8, 2, 9, 4};
    int count = sizeof cards / sizeof cards[0];
    printf("largest: %d\n", largest_card(cards, count));
    return 0;
}
