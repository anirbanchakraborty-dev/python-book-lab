// Finds the smallest card.

#include <stdio.h>

int smallest_card(const int cards[], int count)
{
    int smallest = cards[0];
    for (int i = 1; i < count; i++) {
        if (cards[i] < smallest) {
            smallest = cards[i];
        }
    }
    return smallest;
}

int main(void)
{
    int cards[] = {5, 8, 2, 9, 4};
    printf("smallest: %d\n", smallest_card(cards, 5));
    return 0;
}
