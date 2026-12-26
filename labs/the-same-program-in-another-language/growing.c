// Reads cards one at a time into memory that the program asks for.

#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int arriving[] = {5, 8, 2, 9, 4};
    int room = 2;
    int count = 0;
    int *cards = malloc(room * sizeof *cards);
    if (cards == NULL) {
        return 1;
    }
    for (int i = 0; i < 5; i++) {
        if (count == room) {
            room = room * 2;
            int *moved = realloc(cards, room * sizeof *cards);
            if (moved == NULL) {
                free(cards);
                return 1;
            }
            cards = moved;
        }
        cards[count] = arriving[i];
        count++;
        printf("cards kept: %d, room for %d\n", count, room);
    }
    printf("the last card: %d\n", cards[count - 1]);
    free(cards);
    return 0;
}
