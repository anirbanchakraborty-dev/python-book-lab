// Says whether the cards are in order.

#include <stdbool.h>
#include <stdio.h>

bool in_order(const int cards[], int count)
{
    for (int i = 0; i < count - 1; i++) {
        if (cards[i] > cards[i + 1]) {
            return false;
        }
    }
    return true;
}

int main(void)
{
    int mixed[] = {5, 8, 2, 9, 4};
    int sorted[] = {2, 4, 5, 8, 9};
    printf("%s\n", in_order(mixed, 5) ? "in order" : "not in order");
    printf("%s\n", in_order(sorted, 5) ? "in order" : "not in order");
    return 0;
}
