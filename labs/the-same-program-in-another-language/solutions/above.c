// Counts the cards above a limit.

#include <stdio.h>

int above(const int cards[], int count, int limit)
{
    int found = 0;
    for (int i = 0; i < count; i++) {
        if (cards[i] > limit) {
            found++;
        }
    }
    return found;
}

int main(void)
{
    int cards[] = {5, 8, 2, 9, 4};
    printf("above 4: %d\n", above(cards, 5, 4));
    printf("above 9: %d\n", above(cards, 5, 9));
    return 0;
}
