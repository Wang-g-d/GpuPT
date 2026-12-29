# GPU Architecture and Programming · Practice 10

37 single-answer and 13 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
A grid uses 16 identical blocks, each with 100 threads. Each block independently allocates whole warps of 32 lanes. Report the following metric: allocated warps across the grid.
A. 64
B. 96
C. 65
D. 128
~~~

### Question 2

~~~text
A teaching SIMT stack starts with 15 entries. Each of 12 nested splits replaces the top with two paths and one join token. Then 10 entries are popped. Select every valid conclusion.
A. Peak depth = 39
B. Net increase from start to finish = 14
C. New entries pushed before pops, counting all insertions = 39
D. Final depth = 39
~~~

### Question 3

~~~text
A block streams 14 tiles through one shared buffer. Each tile has 5 words. Each word is loaded once globally then read by 4 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. What is the value for "global word loads"?
A. 20
B. 56
C. 70
D. 35
~~~

### Question 4

~~~text
Compute A[18,3] times B[3,3] with direct dot products. Do not count additions to zero. Select the correct result for: scalar additions.
A. 76
B. 54
C. 108
D. 107
~~~

### Question 5

~~~text
An SM supports 2048 threads, 16 blocks, 65536 registers and 128 KiB shared memory. A block uses 64 threads, 32 registers per thread and 19 KiB shared memory. Warp width 32. Ignore rounding and all other limits. What is the value for "resident warps"?
A. 12
B. 6
C. 2
D. 24
~~~

### Question 6

~~~text
Lanes 0 to 31 read distinct shared words at 20 + lane*26. Word w maps to bank w % 32. Each bank supplies one word per round. Find the service rounds.
A. 0
B. 16
C. 1
D. 2
~~~

### Question 7

~~~text
Each of 160 threads has its own 17-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Select the correct result for: array bytes per thread.
A. 136
B. 69
C. 68
D. 100
~~~

### Question 8

~~~text
From a 128-byte aligned base, lanes 0 through 16 read one 4-byte global word each at byte offset 40 + 32*lane. Count distinct aligned 32-byte sectors. Find the total sector bytes.
A. 68
B. 17
C. 272
D. 544
~~~

### Question 9

~~~text
A grid uses 13 identical blocks, each with 339 threads. Each block independently allocates whole warps of 32 lanes. Report the following metric: allocated warps across the grid.
A. 130
B. 143
C. 138
D. 286
~~~

### Question 10

~~~text
h is a host pointer and d a device pointer to 8-byte elements. Copy 436 elements from d+18 to h+8. Both buffers are large enough. Which statements hold?
A. Elements in the interval being copied = 436
B. CudaMemcpy byte count = 436
C. Source byte offset = 144
D. Destination byte offset = 64
~~~

### Question 11

~~~text
A CUDA block is dim3(11,8,1). Inspect thread (2,4,0). Count 32-lane warps with x varying fastest, using zero-based indices. Find the lane ID.
A. 2
B. 14
C. 4
D. 7
~~~

### Question 12

~~~text
CFG entry J, only exit U. Edges N->X, K->U, W->G, Y->X, W->K, G->Y, X->W, G->N, J->G. For postdominance consider paths reaching the exit. Select the correct result for: immediate postdominator of K.
A. N
B. U
C. Y
D. W
~~~

### Question 13

~~~text
Cover a 48 by 64 image with 16 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Report the following metric: threads in the bottom-right block that skip work.
A. 1
B. 32
C. 4
D. 0
~~~

### Question 14

~~~text
One full warp executes if(lane < 20) { if(lane < 12) A(); else B(); } else C(); After the join, lanes below 1 return; all others call D(). Identify the correct statements.
A. Calls to C = 20
B. Calls to A = 12
C. Calls to D = 31
D. Calls to B = 12
~~~

### Question 15

~~~text
A teaching SIMT stack starts with 17 entries. Each of 3 nested splits replaces the top with two paths and one join token. Then 3 entries are popped. Find the final depth.
A. 17
B. 19
C. 10
D. 20
~~~

### Question 16

~~~text
In a 1-D block of 128 threads, execute if (threadIdx.x % 6 < 4) f(); else g(); Warp width is 32. Report the following metric: threads calling f.
A. 42
B. 43
C. 21
D. 86
~~~

### Question 17

~~~text
From a 128-byte aligned base, lanes 0 through 19 read one 4-byte global word each at byte offset 52 + 12*lane. Count distinct aligned 32-byte sectors. Select every valid conclusion.
A. Distinct sectors = 8
B. Total sector bytes = 256
C. Byte offset of final active lane = 280
D. Useful percentage rounded down = 31
~~~

### Question 18

~~~text
All 32 lanes run 2 instructions. Lanes below 11 then run 17 more, the rest run 13 more. Both paths serialize with no overhead. Report the following metric: inactive lane slots.
A. 500
B. 250
C. 499
D. 524
~~~

### Question 19

~~~text
A dense float32 matrix has 18 rows and 14 columns. Locate entry (14,11) in zero-based indexing. Report the following metric: column-major element offset.
A. 212
B. 207
C. 263
D. 424
~~~

### Question 20

~~~text
An Ascend C kernel partitions a GlobalTensor into 18 disjoint consecutive slices, one per AI Core. Each slice contains 10 tiles of 64 elements, 2 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Find the CopyIn calls across all cores.
A. 10
B. 180
C. 360
D. 640
~~~

### Question 21

~~~text
Cover a 358 by 66 image with 8 by 16 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the threads in the bottom-right block that skip work.
A. 116
B. 232
C. 117
D. 128
~~~

### Question 22

~~~text
10 warps at one PC each have 12 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Report the following metric: unused slots after packing.
A. 8
B. 24
C. 16
D. 20
~~~

### Question 23

~~~text
One full warp executes if(lane < 26) { if(lane < 12) A(); else B(); } else C(); After the join, lanes below 6 return; all others call D(). Which of these claims are true?
A. Calls to A = 12
B. Calls to C = 6
C. Calls to B = 12
D. Calls to D = 26
~~~

### Question 24

~~~text
Each of 320 threads has its own 11-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Report the following metric: array bytes per thread.
A. 45
B. 76
C. 44
D. 88
~~~

### Question 25

~~~text
One full warp executes if(lane < 20) { if(lane < 16) A(); else B(); } else C(); After the join, lanes below 3 return; all others call D(). Find the calls to C.
A. 16
B. 6
C. 11
D. 12
~~~

### Question 26

~~~text
Signal [10, 9, 15, 14, 6], kernel [1, 6, 7]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Report the following metric: output at index 0.
A. 34
B. 197
C. 139
D. 169
~~~

### Question 27

~~~text
Compute A[12,3] times B[3,10] with direct dot products. Do not count additions to zero. What is the value for "scalar additions"?
A. 120
B. 239
C. 36
D. 240
~~~

### Question 28

~~~text
Shared memory holds 6 independent arrays of 13 rows and 10 float32 columns. Each row is padded with 4 additional float32 values. Which of these claims are true?
A. Padding bytes in total = 1248
B. Bytes for all arrays = 4368
C. Row stride in bytes = 56
D. Unpadded bytes across all arrays = 3120
~~~

### Question 29

~~~text
For an interior 21 by 5 output tile (width by height), stage the entire input rectangle with radius 2 on every side. Each float is 4 bytes. Identify the correct statements.
A. Staged elements = 225
B. Staged input width = 25
C. Input bytes = 225
D. Halo elements = 104
~~~

### Question 30

~~~text
From a 128-byte aligned base, lanes 0 through 4 read one 4-byte global word each at byte offset 28 + 24*lane. Count distinct aligned 32-byte sectors. Select the correct result for: total sector bytes.
A. 20
B. 512
C. 128
D. 4
~~~

### Question 31

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 128 KiB shared memory. A block uses 160 threads, 24 registers per thread and 7 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Select the correct result for: resident warps.
A. 45
B. 48
C. 90
D. 5
~~~

### Question 32

~~~text
An Ascend C kernel partitions a GlobalTensor into 25 disjoint consecutive slices, one per AI Core. Each slice contains 12 tiles of 32 elements, 2 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Which statements hold?
A. CopyIn calls across all cores = 300
B. Bytes read per core = 768
C. Element offset for core 20 = 7680
D. Bytes for two input tiles = 128
~~~

### Question 33

~~~text
CFG entry B, only exit E. Edges U->W, U->V, C->U, V->F, W->V, B->C, V->C, C->X, X->W, F->E. For postdominance consider paths reaching the exit. Select the correct result for: immediate postdominator of C.
A. U
B. B
C. E
D. V
~~~

### Question 34

~~~text
CFG entry A, only exit N. Edges K->F, F->M, A->F, K->H, H->N, F->Z, P->K, M->P, Z->P. For postdominance consider paths reaching the exit. Find the immediate postdominator of K.
A. F
B. H
C. M
D. P
~~~

### Question 35

~~~text
Lanes 0 to 24 read distinct shared words at 22 + lane*13. Word w maps to bank w % 32. Each bank supplies one word per round. Find the service rounds.
A. 1
B. 25
C. 5
D. 2
~~~

### Question 36

~~~text
Lanes 0 to 12 read distinct shared words at 26 + lane*51. Word w maps to bank w % 32. Each bank supplies one word per round. Find the service rounds.
A. 13
B. 5
C. 1
D. 2
~~~

### Question 37

~~~text
6 warps at one PC each have 6 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Report the following metric: unused slots after packing.
A. 26
B. 28
C. 4
D. 56
~~~

### Question 38

~~~text
Only lanes 5 through 28 inclusive participate in a 32-lane warp. Predicate P is lane % 2 == 1. Bit j represents lane j. Select the correct result for: active lanes failing P.
A. 12
B. 11
C. 6
D. 8
~~~

### Question 39

~~~text
Lanes 0 to 31 read distinct shared words at 4 + lane*31. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "service rounds"?
A. 32
B. 0
C. 2
D. 1
~~~

### Question 40

~~~text
In a 1-D block of 192 threads, execute if (threadIdx.x % 6 < 1) f(); else g(); Warp width is 32. What is the value for "threads calling f"?
A. 33
B. 64
C. 32
D. 16
~~~

### Question 41

~~~text
A CUDA block is dim3(8,15,1). Inspect thread (1,5,0). Count 32-lane warps with x varying fastest, using zero-based indices. Identify the correct statements.
A. Lane ID = 9
B. Warp index = 1
C. Warps allocated to the block = 4
D. Linear thread rank = 1
~~~

### Question 42

~~~text
Compute A[14,3] times B[3,6] with direct dot products. Do not count additions to zero. Identify the correct statements.
A. Output elements = 42
B. Entries in matrix A = 42
C. Scalar additions = 168
D. Scalar multiplies = 252
~~~

### Question 43

~~~text
For an interior 3 by 11 output tile (width by height), stage the entire input rectangle with radius 9 on every side. Each float is 4 bytes. Select the correct result for: halo elements.
A. 252
B. 324
C. 576
D. 609
~~~

### Question 44

~~~text
CFG entry A, only exit W. Edges Y->T, T->V, J->G, A->T, T->J, V->G, G->Y, L->W, Y->L. For postdominance consider paths reaching the exit. Select every valid conclusion.
A. Immediate dominator of G = T
B. Nodes with two outgoing edges = 1
C. Immediate postdominator of V = G
D. Back edges (target dominates source) = 1
~~~

### Question 45

~~~text
CFG entry N, only exit W. Edges F->A, A->C, P->W, L->F, C->L, F->H, N->F, L->P, H->C, A->L. For postdominance consider paths reaching the exit. What is the value for "immediate postdominator of C"?
A. L
B. H
C. P
D. F
~~~

### Question 46

~~~text
For an interior 5 by 16 output tile (width by height), stage the entire input rectangle with radius 4 on every side. Each float is 4 bytes. Identify the correct statements.
A. Halo elements = 232
B. Input bytes = 1248
C. Staged input width = 13
D. Staged elements = 312
~~~

### Question 47

~~~text
Cover a 486 by 101 image with 8 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. What is the value for "threads in the bottom-right block that skip work"?
A. 30
B. 34
C. 64
D. 17
~~~

### Question 48

~~~text
Cover a 468 by 205 image with 8 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Identify the correct statements.
A. Valid threads in the bottom-right block = 64
B. Threads launched = 98176
C. Blocks launched = 1534
D. Unused threads = 44
~~~

### Question 49

~~~text
Cover a 339 by 119 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the threads in the bottom-right block that skip work.
A. 123
B. 61
C. 256
D. 133
~~~

### Question 50

~~~text
h is a host pointer and d a device pointer to 4-byte elements. Copy 407 elements from h+3 to d+15. Both buffers are large enough. Select the correct result for: source byte offset.
A. 11
B. 3
C. 12
D. 6
~~~
