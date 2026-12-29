# GPU Architecture and Programming · Practice 06

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
Only lanes 2 through 25 inclusive participate in a 32-lane warp. Predicate P is lane % 2 == 1. Bit j represents lane j. Find the active lanes failing P.
A. 23
B. 20
C. 12
D. 6
~~~

### Question 2

~~~text
For an interior 13 by 6 output tile (width by height), stage the entire input rectangle with radius 7 on every side. Each float is 4 bytes. Which statements hold?
A. Halo elements = 462
B. Staged input width = 20
C. Input bytes = 2160
D. Staged elements = 78
~~~

### Question 3

~~~text
Cover a 609 by 97 image with 16 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Identify the correct statements.
A. Unused threads = 64896
B. Threads launched = 59073
C. Threads in the bottom-right block that skip work = 127
D. Blocks launched = 507
~~~

### Question 4

~~~text
A CUDA block is dim3(11,14,1). Inspect thread (0,10,0). Count 32-lane warps with x varying fastest, using zero-based indices. Identify the correct statements.
A. Lane ID = 14
B. Linear thread rank = 110
C. Warps allocated to the block = 4
D. Warp index = 3
~~~

### Question 5

~~~text
A dense float32 matrix has 23 rows and 3 columns. Locate entry (20,2) in zero-based indexing. Report the following metric: column-major element offset.
A. 62
B. 132
C. 66
D. 26
~~~

### Question 6

~~~text
One full warp executes if(lane < 18) { if(lane < 11) A(); else B(); } else C(); After the join, lanes below 7 return; all others call D(). Identify the correct statements.
A. Calls to A = 11
B. Calls to B = 7
C. Calls to D = 25
D. Calls to C = 14
~~~

### Question 7

~~~text
For an interior 7 by 8 output tile (width by height), stage the entire input rectangle with radius 8 on every side. Each float is 4 bytes. Find the halo elements.
A. 248
B. 256
C. 496
D. 240
~~~

### Question 8

~~~text
A grid uses 7 identical blocks, each with 222 threads. Each block independently allocates whole warps of 32 lanes. Find the fully populated warps across the grid.
A. 84
B. 48
C. 42
D. 49
~~~

### Question 9

~~~text
13 warps at one PC each have 26 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Find the unused slots after packing.
A. 15
B. 14
C. 18
D. 28
~~~

### Question 10

~~~text
Cover a 817 by 197 image with 32 by 16 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the unused threads.
A. 24214
B. 6053
C. 427
D. 12107
~~~

### Question 11

~~~text
Cover a 496 by 29 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: unused threads.
A. 176
B. 2001
C. 2000
D. 4000
~~~

### Question 12

~~~text
All 32 lanes run 4 instructions. Lanes below 4 then run 25 more, the rest run 18 more. Both paths serialize with no overhead. Which of these claims are true?
A. Inactive lane slots = 772
B. Useful lane-instructions = 732
C. Warp instructions issued = 47
D. Utilization in percent (floor) = 48
~~~

### Question 13

~~~text
A grid uses 23 identical blocks, each with 159 threads. Each block independently allocates whole warps of 32 lanes. What is the value for "fully populated warps across the grid"?
A. 184
B. 115
C. 114
D. 92
~~~

### Question 14

~~~text
Cover a 643 by 132 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: unused threads.
A. 660
B. 692
C. 661
D. 1320
~~~

### Question 15

~~~text
One full warp executes if(lane < 27) { if(lane < 15) A(); else B(); } else C(); After the join, lanes below 4 return; all others call D(). What is the value for "calls to C"?
A. 27
B. 17
C. 5
D. 2
~~~

### Question 16

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 64 KiB shared memory. A block uses 192 threads, 56 registers per thread and 17 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Identify the correct statements.
A. Registers allocated per block = 65536
B. Resident warps = 18
C. Resident blocks = 3
D. Occupancy in percent rounded down = 37
~~~

### Question 17

~~~text
A CUDA block is dim3(17,19,1). Inspect thread (1,9,0). Count 32-lane warps with x varying fastest, using zero-based indices. What is the value for "lane ID"?
A. 1
B. 13
C. 9
D. 26
~~~

### Question 18

~~~text
Compute A[19,10] times B[10,10] with direct dot products. Do not count additions to zero. Select the correct result for: scalar additions.
A. 1900
B. 1711
C. 3420
D. 1710
~~~

### Question 19

~~~text
Each of 64 threads has its own 4-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Find the array bytes per thread.
A. 32
B. 4
C. 16
D. 8
~~~

### Question 20

~~~text
An Ascend C kernel partitions a GlobalTensor into 13 disjoint consecutive slices, one per AI Core. Each slice contains 9 tiles of 64 elements, 4 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Select the correct result for: CopyIn calls across all cores.
A. 234
B. 9
C. 117
D. 13
~~~

### Question 21

~~~text
A kernel launch is asynchronous. Which call waits for preceding work in a particular stream and can report an execution error?
A. cudaGetLastError() alone
B. cudaGetDeviceCount()
C. cudaPeekAtLastError() alone
D. cudaStreamSynchronize(stream)
~~~

### Question 22

~~~text
Signal [3, 12, 14, 9, 20], kernel [2, 1, 5]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Find the output at index 2.
A. 88
B. 274
C. 137
D. 43
~~~

### Question 23

~~~text
A block streams 10 tiles through one shared buffer. Each tile has 10 words. Each word is loaded once globally then read by 6 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Report the following metric: global word loads.
A. 99
B. 100
C. 60
D. 50
~~~

### Question 24

~~~text
Cover a 935 by 184 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. What is the value for "unused threads"?
A. 4599
B. 4600
C. 200
D. 2300
~~~

### Question 25

~~~text
CFG entry K, only exit N. Edges M->E, A->M, C->Y, T->E, A->N, E->A, T->M, E->C, K->C, Y->M, C->T. For postdominance consider paths reaching the exit. Select the correct result for: immediate postdominator of C.
A. M
B. A
C. Y
D. E
~~~

### Question 26

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 64 KiB shared memory. A block uses 160 threads, 48 registers per thread and 24 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Report the following metric: resident warps.
A. 10
B. 5
C. 48
D. 20
~~~

### Question 27

~~~text
Which descriptions of the Ascend software stack are accurate?
A. Graph Engine supports graph compilation and execution management.
B. Ascend C is used for custom operator development.
C. A graph execution engine and a physical AI Core serve different roles.
D. CANN provides software support for Ascend processors.
~~~

### Question 28

~~~text
All 32 lanes run 4 instructions. Lanes below 20 then run 7 more, the rest run 4 more. Both paths serialize with no overhead. Which statements hold?
A. Useful lane-instructions = 316
B. Utilization in percent (floor) = 65
C. Warp instructions issued = 15
D. Inactive lane slots = 164
~~~

### Question 29

~~~text
Lanes 0 to 31 read distinct shared words at 4 + lane*58. Word w maps to bank w % 32. Each bank supplies one word per round. Which of these claims are true?
A. Unused banks = 16
B. Last lane bank ID = 4
C. Service rounds = 2
D. Banks used = 2
~~~

### Question 30

~~~text
Lanes 0 to 31 read distinct shared words at 17 + lane*34. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "service rounds"?
A. 16
B. 4
C. 32
D. 2
~~~

### Question 31

~~~text
CFG entry P, only exit W. Edges L->T, Y->H, U->W, H->U, T->Y, L->M, H->L, P->L, U->Y, M->Y. For postdominance consider paths reaching the exit. Select every valid conclusion.
A. Immediate postdominator of L = Y
B. Immediate dominator of T = W
C. Back edges (target dominates source) = 2
D. Nodes with two outgoing edges = 1
~~~

### Question 32

~~~text
Shared memory holds 4 independent arrays of 4 rows and 7 float32 columns. Each row is padded with 4 additional float32 values. Select the correct result for: padding bytes in total.
A. 512
B. 256
C. 64
D. 257
~~~

### Question 33

~~~text
Two lanes in one warp choose different branch targets. In the serialized SIMT model, what happens?
A. Every lane commits both paths
B. The warp becomes two permanent blocks
C. Each path runs with its own mask
D. The branch must cause a trap
~~~

### Question 34

~~~text
From a 128-byte aligned base, lanes 0 through 6 read one 4-byte global word each at byte offset 24 + 20*lane. Count distinct aligned 32-byte sectors. What is the value for "total sector bytes"?
A. 28
B. 80
C. 5
D. 160
~~~

### Question 35

~~~text
Why might a runtime-variable subscript cause a private array to use local memory?
A. It forces every array into shared memory
B. It changes the array to host memory
C. It removes the array lifetime
D. It can prevent scalarization into registers
~~~

### Question 36

~~~text
Signal [6, 20, 19, 16, 7], kernel [4, 6, 5]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Select the correct result for: output at index 2.
A. 219
B. 42
C. 239
D. 207
~~~

### Question 37

~~~text
Only lanes 5 through 24 inclusive participate in a 32-lane warp. Predicate P is lane % 4 == 1. Bit j represents lane j. Which statements hold?
A. Lowest lane ID satisfying P among participants = 5
B. True-path mask as an unsigned integer = 2236960
C. Active lanes failing P = 5
D. Lanes taking P = 20
~~~

### Question 38

~~~text
Lanes 0 to 10 read distinct shared words at 13 + lane*16. Word w maps to bank w % 32. Each bank supplies one word per round. Select the correct result for: service rounds.
A. 2
B. 11
C. 6
D. 16
~~~

### Question 39

~~~text
From a 128-byte aligned base, lanes 0 through 22 read one 4-byte global word each at byte offset 72 + 4*lane. Count distinct aligned 32-byte sectors. Report the following metric: total sector bytes.
A. 128
B. 129
C. 512
D. 256
~~~

### Question 40

~~~text
Shared memory holds 3 independent arrays of 21 rows and 11 float32 columns. Each row is padded with 5 additional float32 values. Which of these claims are true?
A. Padding bytes in total = 1260
B. Row stride in bytes = 64
C. Bytes for all arrays = 4032
D. Unpadded bytes across all arrays = 2772
~~~

### Question 41

~~~text
h is a host pointer and d a device pointer to 4-byte elements. Copy 458 elements from h+16 to d+7. Both buffers are large enough. Report the following metric: source byte offset.
A. 64
B. 32
C. 16
D. 28
~~~

### Question 42

~~~text
A dense float32 matrix has 18 rows and 19 columns. Locate entry (6,18) in zero-based indexing. Which statements hold?
A. Row-major byte offset = 528
B. Row-major element offset = 132
C. Matrix size in bytes = 1368
D. Column-major element offset = 330
~~~

### Question 43

~~~text
CFG entry F, only exit T. Edges A->H, J->E, H->E, A->X, X->J, Z->E, F->X, X->Z, E->A, H->T. For postdominance consider paths reaching the exit. What is the value for "immediate postdominator of J"?
A. H
B. E
C. X
D. F
~~~

### Question 44

~~~text
CFG entry C, only exit K. Edges A->K, A->Z, F->D, P->Z, Z->F, D->V, V->F, F->A, C->D, D->P, V->Z. For postdominance consider paths reaching the exit. What is the value for "immediate postdominator of V"?
A. D
B. F
C. P
D. Z
~~~

### Question 45

~~~text
A teaching SIMT stack starts with 20 entries. Each of 18 nested splits replaces the top with two paths and one join token. Then 16 entries are popped. Select the correct result for: final depth.
A. 40
B. 58
C. 22
D. 56
~~~

### Question 46

~~~text
From a 128-byte aligned base, lanes 0 through 20 read one 4-byte global word each at byte offset 32 + 20*lane. Count distinct aligned 32-byte sectors. Select the correct result for: total sector bytes.
A. 1664
B. 416
C. 832
D. 84
~~~

### Question 47

~~~text
For an interior 16 by 18 output tile (width by height), stage the entire input rectangle with radius 4 on every side. Each float is 4 bytes. Select the correct result for: halo elements.
A. 624
B. 64
C. 272
D. 336
~~~

### Question 48

~~~text
In a 1-D block of 96 threads, execute if (threadIdx.x % 2 < 1) f(); else g(); Warp width is 32. Find the threads calling f in the last warp.
A. 8
B. 1
C. 15
D. 16
~~~

### Question 49

~~~text
CFG entry D, only exit H. Edges A->P, J->U, A->J, U->R, J->T, D->J, R->A, T->R, P->H, P->R. For postdominance consider paths reaching the exit. Select the correct result for: immediate postdominator of P.
A. H
B. T
C. J
D. U
~~~

### Question 50

~~~text
All 32 lanes run 5 instructions. Lanes below 18 then run 7 more, the rest run 3 more. Both paths serialize with no overhead. Select every valid conclusion.
A. Useful lane-instructions = 328
B. Inactive lane slots = 320
C. Warp instructions issued = 15
D. Utilization in percent (floor) = 56
~~~
