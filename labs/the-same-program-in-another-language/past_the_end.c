// Asks for a sixth card when there are five.
// Run it only with the checkers: C does not say what happens here.

#include <stdio.h>

int main(void)
{
    int cards[] = {5, 8, 2, 9, 4};
    int position = 5;
    fprintf(stderr, "asking for position %d\n", position);
    fprintf(stderr, "card: %d\n", cards[position]);
    fprintf(stderr, "still running\n");
    return 0;
}
