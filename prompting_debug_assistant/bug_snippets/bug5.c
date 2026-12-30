#include <stdio.h>

int main(void) {
    int numbers[3] = {10, 20, 30};
    int total = 0;
    int i;

    for (i = 0; i <= 3; i++) {
        total += numbers[i]
    }

    printf("Total: %d\n", total);
    return 0;
}
