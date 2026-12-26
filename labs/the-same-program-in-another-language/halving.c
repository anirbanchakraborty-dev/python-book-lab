// Finds a number in a sorted array by halving.

#include <stdio.h>

// Return a position of the number, or -1 if it is not there.
int find(const int numbers[], int count, int wanted)
{
    int low = 0;
    int high = count - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        if (numbers[middle] == wanted) {
            return middle;
        }
        if (numbers[middle] < wanted) {
            low = middle + 1;
        } else {
            high = middle - 1;
        }
    }
    return -1;
}

int main(void)
{
    int prices[] = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91};
    int count = sizeof prices / sizeof prices[0];
    int wanted[] = {23, 2, 91, 24};
    for (int i = 0; i < 4; i++) {
        printf("%d is at position %d\n", wanted[i], find(prices, count, wanted[i]));
    }
    return 0;
}
