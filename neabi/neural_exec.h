#ifndef NEURAL_EXEC_H
#define NEURAL_EXEC_H
#include <stddef.h>
#include <stdint.h>
#define NEX_MAX 64
#define NEX_WIDTH 16
typedef enum { NEX_INPUT=1, NEX_LINEAR=2, NEX_TANH=3, NEX_ADD=4 } nex_kind;
typedef struct {
    uint32_t id;
    nex_kind kind;
    uint32_t input_a, input_b;
    size_t rows, cols;
    float weights[NEX_WIDTH*NEX_WIDTH];
    float bias[NEX_WIDTH];
} nex_node;
typedef struct {
    uint32_t id;
    size_t width;
    float values[NEX_WIDTH];
} nex_value;
typedef struct {
    nex_value values[NEX_MAX];
    size_t count;
} nex_result;
int nex_run(const nex_node *nodes, size_t count, const float *input, size_t input_width, nex_result *out);
#endif
