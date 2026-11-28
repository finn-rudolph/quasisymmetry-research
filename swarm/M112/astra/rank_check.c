/* Verify membership of coordinate rows in a rational row space.
   Input: row and column counts, number of nonzero entries, number of
   targets, target column indices, then triples (row, column, integer). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <flint/fmpz.h>
#include <flint/fmpz_mat.h>
#include <flint/nmod_mat.h>

typedef struct {
    slong row;
    slong col;
    fmpz_t value;
} Entry;

int main(int argc, char **argv)
{
    const ulong prime = 32003;
    for (ulong d = 2; d*d <= prime; ++d)
        if (prime % d == 0) return 1;
    slong rows, cols, count, targets;
    if (scanf("%ld%ld%ld%ld", &rows, &cols, &count, &targets) != 4 ||
        rows <= 0 || cols <= 0 || count <= 0 || targets <= 0)
        return 1;
    slong *target = calloc(targets, sizeof(*target));
    slong *row_index = calloc(rows, sizeof(*row_index));
    slong *col_index = calloc(cols, sizeof(*col_index));
    Entry *entries = calloc(count, sizeof(*entries));
    if (!target || !row_index || !col_index || !entries) return 1;
    for (slong i = 0; i < targets; ++i)
        if (scanf("%ld", &target[i]) != 1 || target[i] < 0 || target[i] >= cols) return 1;

    nmod_mat_t matrix, kernel;
    nmod_mat_init(matrix, rows, cols, prime);
    nmod_mat_init(kernel, cols, cols, prime);
    for (slong i = 0; i < count; ++i) {
        Entry *entry = &entries[i];
        char decimal[4096];
        if (scanf("%ld%ld%4095s", &entry->row, &entry->col, decimal) != 3 ||
            entry->row < 0 || entry->row >= rows || entry->col < 0 || entry->col >= cols)
            return 1;
        fmpz_init(entry->value);
        if (fmpz_set_str(entry->value, decimal, 10) != 0) return 1;
        nmod_mat_entry(matrix, entry->row, entry->col) = fmpz_fdiv_ui(entry->value, prime);
    }
    slong nullity = nmod_mat_nullspace(kernel, matrix);
    nmod_mat_clear(matrix);
    slong outside = 0;
    for (slong i = 0; i < cols; ++i) {
        for (slong j = 0; j < nullity; ++j) {
            if (nmod_mat_entry(kernel, i, j)) {
                col_index[i] = ++outside;
                break;
            }
        }
    }
    nmod_mat_clear(kernel);
    for (slong i = 0; i < targets; ++i)
        if (col_index[target[i]] != 0) return 1;
    if (argc == 2 && strcmp(argv[1], "--kernel") == 0) {
        printf("%ld\n", nullity);
        for (slong i = 0; i < cols; ++i)
            if (col_index[i] != 0) printf("%ld\n", i);
        for (slong i = 0; i < count; ++i) fmpz_clear(entries[i].value);
        free(entries);
        free(target);
        free(row_index);
        free(col_index);
        return 0;
    }
    slong active = 0;
    for (slong i = 0; i < count; ++i) {
        const Entry *e = &entries[i];
        if (col_index[e->col] && !row_index[e->row]) row_index[e->row] = ++active;
    }
    fmpz_mat_t restricted;
    fmpz_mat_init(restricted, active, outside);
    for (slong i = 0; i < count; ++i) {
        Entry *e = &entries[i];
        if (col_index[e->col])
            fmpz_set(fmpz_mat_entry(restricted, row_index[e->row]-1, col_index[e->col]-1),
                     e->value);
        fmpz_clear(e->value);
    }
    slong rank = fmpz_mat_rank(restricted);
    fmpz_mat_clear(restricted);
    free(entries);
    free(target);
    free(row_index);
    free(col_index);
    printf("rows %ld, columns %ld, modular nullity %ld, selected columns %ld, rational rank %ld\n",
           rows, cols, nullity, outside, rank);
    return rank != outside-nullity;
}
