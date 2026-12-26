// Answers the questions to ask of a new language, for C.

#include <limits.h>
#include <stdio.h>
#include <string.h>

int main(void)
{
    printf("7 / 2 is %d\n", 7 / 2);
    printf("7.0 / 2 is %.1f\n", 7.0 / 2);
    printf("-7 / 2 is %d\n", -7 / 2);

    printf("the largest int is %d\n", INT_MAX);

    printf("length of café: %d\n", (int)strlen("café"));

    int count = 0;
    if (count) {
        printf("0 counts as true\n");
    } else {
        printf("0 counts as false\n");
    }

    int first[] = {5, 8};
    int *second = first;
    second[0] = 99;
    printf("after a change through the second name: %d\n", first[0]);
    return 0;
}
