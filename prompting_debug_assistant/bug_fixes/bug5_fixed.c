#include <stdio.h>

int main(void) {
    int numbers[] = {1, 2, 3};
    int total = 0;

    for (int i = 0; i < 3; i++) {
        total += numbers[i];
    }

    printf("Bug 5: %d\n", total);

    if (total != 6) {
        return 1;
    }

    printf("Bug 5 passed!\n");
    return 0;
}
