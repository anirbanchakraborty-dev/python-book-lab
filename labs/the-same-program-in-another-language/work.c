// Counts the work of both methods.

#include <stdio.h>

// Count how often a card is compared with the largest so far.
int comparisons(const int cards[], int length)
{
    int count = 0;
    int largest = cards[0];
    for (int i = 1; i < length; i++) {
        count++;
        if (cards[i] > largest) {
            largest = cards[i];
        }
    }
    return count;
}

// Count the numbers looked at while halving.
int looks(const int numbers[], int length, int wanted)
{
    int count = 0;
    int low = 0;
    int high = length - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        count++;
        if (numbers[middle] == wanted) {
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

int main(void)
{
    int cards[] = {5, 8, 2, 9, 4};
    printf("5 cards: %d comparisons\n", comparisons(cards, 5));

    int numbers[1000];
    for (int i = 0; i < 1000; i++) {
        numbers[i] = 3 * (i + 1);
    }
    printf("1000 cards: %d comparisons\n", comparisons(numbers, 1000));

    int wanted[] = {3, 1500, 2190, 3000, 2000};
    for (int i = 0; i < 5; i++) {
        printf("looking for %d: %d looks\n", wanted[i],
               looks(numbers, 1000, wanted[i]));
    }
    return 0;
}
