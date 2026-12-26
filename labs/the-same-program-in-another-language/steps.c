// Prints each decision of both methods.

#include <stdio.h>

int main(void)
{
    int cards[] = {5, 8, 2, 9, 4};
    int largest = cards[0];
    printf("first card %d\n", largest);
    for (int i = 1; i < 5; i++) {
        int card = cards[i];
        if (card > largest) {
            printf("card %d is more than %d, so it is the largest\n", card, largest);
            largest = card;
        } else {
            printf("card %d is not more than %d\n", card, largest);
        }
    }

    int prices[] = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91};
    int wanted = 23;
    int low = 0;
    int high = 9;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        printf("low %d, high %d, middle %d, price %d\n", low, high, middle,
               prices[middle]);
        if (prices[middle] == wanted) {
            break;
        }
        if (prices[middle] < wanted) {
            low = middle + 1;
        } else {
            high = middle - 1;
        }
    }
    return 0;
}
