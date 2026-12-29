# GPU Architecture and Programming · Practice 05

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
After all threads cooperatively write a shared tile, which operation provides a block-wide barrier before peer reads?
A. __syncthreads()
B. An ordinary shared load
C. __threadfence() alone
D. __syncwarp() in just one warp
~~~

### Question 2

~~~text
Signal [11, 3, 8, 1, 12], kernel [6, 2, 4]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. What is the value for "output at index 1"?
A. 38
B. 39
C. 76
D. 98
~~~

### Question 3

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 96 KiB shared memory. A block uses 96 threads, 24 registers per thread and 20 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Find the resident blocks.
A. 3
B. 4
C. 2
D. 0
~~~

### Question 4

~~~text
A grid uses 12 identical blocks, each with 413 threads. Each block independently allocates whole warps of 32 lanes. Select the correct result for: idle slots across the grid.
A. 18
B. 156
C. 3
D. 36
~~~

### Question 5

~~~text
A grid uses 22 identical blocks, each with 304 threads. Each block independently allocates whole warps of 32 lanes. What is the value for "idle slots across the grid"?
A. 353
B. 16
C. 352
D. 704
~~~

### Question 6

~~~text
CFG entry V, only exit N. Edges K->N, J->L, J->G, Y->H, K->Y, G->Y, L->Y, H->K, V->J. For postdominance consider paths reaching the exit. What is the value for "immediate dominator of J"?
A. L
B. H
C. Y
D. V
~~~

### Question 7

~~~text
An SM supports 2048 threads, 16 blocks, 65536 registers and 96 KiB shared memory. A block uses 256 threads, 24 registers per thread and 14 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Select the correct result for: resident blocks.
A. 6
B. 3
C. 16
D. 5
~~~

### Question 8

~~~text
From a 128-byte aligned base, lanes 0 through 15 read one 4-byte global word each at byte offset 56 + 32*lane. Count distinct aligned 32-byte sectors. What is the value for "distinct sectors"?
A. 32
B. 2
C. 8
D. 16
~~~

### Question 9

~~~text
In a 1-D block of 64 threads, execute if (threadIdx.x % 5 < 1) f(); else g(); Warp width is 32. Report the following metric: threads calling g.
A. 102
B. 51
C. 64
D. 52
~~~

### Question 10

~~~text
A CUDA block is dim3(25,17,1). Inspect thread (6,15,0). Count 32-lane warps with x varying fastest, using zero-based indices. Select the correct result for: linear thread rank.
A. 21
B. 6
C. 117
D. 381
~~~

### Question 11

~~~text
Lanes 0 to 13 read distinct shared words at 7 + lane*23. Word w maps to bank w % 32. Each bank supplies one word per round. Select every valid conclusion.
A. Unused banks = 18
B. Banks used = 14
C. Last lane bank ID = 18
D. Service rounds = 1
~~~

### Question 12

~~~text
Only lanes 8 through 20 inclusive participate in a 32-lane warp. Predicate P is lane % 3 == 2. Bit j represents lane j. Select every valid conclusion.
A. Lowest lane ID satisfying P among participants = 8
B. True-path mask as an unsigned integer = 1198336
C. Active lanes failing P = 8
D. Lanes taking P = 5
~~~

### Question 13

~~~text
All 32 lanes run 6 instructions. Lanes below 24 then run 6 more, the rest run 4 more. Both paths serialize with no overhead. Find the useful lane-instructions.
A. 368
B. 736
C. 369
D. 512
~~~

### Question 14

~~~text
A teaching SIMT stack starts with 12 entries. Each of 8 nested splits replaces the top with two paths and one join token. Then 4 entries are popped. Report the following metric: peak depth.
A. 24
B. 14
C. 20
D. 28
~~~

### Question 15

~~~text
Shared memory holds 9 independent arrays of 18 rows and 15 float32 columns. Each row is padded with 2 additional float32 values. Find the bytes for all arrays.
A. 11016
B. 11017
C. 2754
D. 22032
~~~

### Question 16

~~~text
A dense float32 matrix has 24 rows and 19 columns. Locate entry (15,12) in zero-based indexing. Report the following metric: row-major element offset.
A. 243
B. 303
C. 148
D. 297
~~~

### Question 17

~~~text
In a 1-D block of 160 threads, execute if (threadIdx.x % 8 < 4) f(); else g(); Warp width is 32. Find the threads calling g.
A. 160
B. 112
C. 81
D. 80
~~~

### Question 18

~~~text
Only lanes 6 through 27 inclusive participate in a 32-lane warp. Predicate P is lane % 7 == 0. Bit j represents lane j. What is the value for "true-path mask as an unsigned integer"?
A. 1056832
B. 2113663
C. 3
D. 2113664
~~~

### Question 19

~~~text
One full warp executes if(lane < 19) { if(lane < 10) A(); else B(); } else C(); After the join, lanes below 6 return; all others call D(). Find the calls to B.
A. 22
B. 19
C. 9
D. 10
~~~

### Question 20

~~~text
Cover a 398 by 79 image with 32 by 16 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: threads in the bottom-right block that skip work.
A. 604
B. 302
C. 210
D. 512
~~~

### Question 21

~~~text
Lanes 0 to 21 read distinct shared words at 9 + lane*37. Word w maps to bank w % 32. Each bank supplies one word per round. Select the correct result for: banks used.
A. 21
B. 22
C. 11
D. 1
~~~

### Question 22

~~~text
16 warps at one PC each have 13 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Which statements hold?
A. Warps after packing = 7
B. Unused slots after packing = 304
C. Active threads after regrouping = 208
D. Warp issues saved per instruction = 9
~~~

### Question 23

~~~text
Compute A[7,4] times B[4,2] with direct dot products. Do not count additions to zero. Identify the correct statements.
A. Scalar additions = 28
B. Scalar multiplies = 56
C. Entries in matrix A = 8
D. Output elements = 14
~~~

### Question 24

~~~text
CFG entry U, only exit D. Edges E->M, F->E, M->V, U->F, Z->M, V->R, R->D, R->M, F->Z. For postdominance consider paths reaching the exit. Select every valid conclusion.
A. Immediate dominator of V = M
B. Immediate postdominator of E = M
C. Nodes with two outgoing edges = 1
D. Back edges (target dominates source) = 1
~~~

### Question 25

~~~text
Cover a 325 by 55 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. What is the value for "threads in the bottom-right block that skip work"?
A. 17
B. 16
C. 8
D. 15
~~~

### Question 26

~~~text
Cover a 207 by 124 image with 16 by 16 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Identify the correct statements.
A. Threads in the bottom-right block that skip work = 76
B. Unused threads = 956
C. Valid threads in the bottom-right block = 180
D. Threads launched = 104
~~~

### Question 27

~~~text
From a 128-byte aligned base, lanes 0 through 12 read one 4-byte global word each at byte offset 24 + 8*lane. Count distinct aligned 32-byte sectors. Report the following metric: distinct sectors.
A. 3
B. 2
C. 0
D. 4
~~~

### Question 28

~~~text
CFG entry W, only exit K. Edges G->K, F->C, C->T, G->C, J->C, N->F, T->G, W->N, J->T, N->J. For postdominance consider paths reaching the exit. Find the immediate dominator of N.
A. J
B. K
C. T
D. W
~~~

### Question 29

~~~text
Which runtime call returns the calling host thread's last CUDA error and resets that error state?
A. cudaGetLastError()
B. cudaGetDeviceProperties()
C. cudaPeekAtLastError()
D. cudaDriverGetVersion()
~~~

### Question 30

~~~text
CFG entry D, only exit G. Edges F->P, M->Z, D->V, N->Z, Z->P, V->F, F->Z, P->M, V->N, M->G. For postdominance consider paths reaching the exit. Find the immediate dominator of V.
A. F
B. D
C. Z
D. G
~~~

### Question 31

~~~text
A block streams 6 tiles through one shared buffer. Each tile has 16 words. Each word is loaded once globally then read by 3 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Find the barrier phases.
A. 22
B. 12
C. 11
D. 43
~~~

### Question 32

~~~text
Cover a 774 by 105 image with 16 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Report the following metric: threads in the bottom-right block that skip work.
A. 128
B. 6
C. 61
D. 122
~~~

### Question 33

~~~text
Cover a 576 by 113 image with 16 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Identify the correct statements.
A. Threads launched = 66816
B. Blocks launched = 65
C. Threads in the bottom-right block that skip work = 64
D. Unused threads = 1728
~~~

### Question 34

~~~text
A dense float32 matrix has 3 rows and 12 columns. Locate entry (1,7) in zero-based indexing. Which statements hold?
A. Matrix size in bytes = 144
B. Row-major element offset = 19
C. Column-major element offset = 22
D. Row-major byte offset = 76
~~~

### Question 35

~~~text
From a 128-byte aligned base, lanes 0 through 18 read one 4-byte global word each at byte offset 80 + 24*lane. Count distinct aligned 32-byte sectors. Select the correct result for: distinct sectors.
A. 15
B. 3
C. 19
D. 30
~~~

### Question 36

~~~text
Each of 96 threads has its own 24-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Identify the correct statements.
A. Combined array bytes = 9216
B. Total private array elements allocated = 2304
C. Array bytes per thread = 384
D. Distinct array elements accessed if every thread reads its own element 0 = 96
~~~

### Question 37

~~~text
One full warp executes if(lane < 26) { if(lane < 16) A(); else B(); } else C(); After the join, lanes below 4 return; all others call D(). Select every valid conclusion.
A. Calls to D = 28
B. Calls to A = 16
C. Calls to C = 16
D. Calls to B = 10
~~~

### Question 38

~~~text
Lanes 0 to 31 read distinct shared words at 12 + lane*3. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "banks used"?
A. 3
B. 1
C. 16
D. 32
~~~

### Question 39

~~~text
All 32 lanes run 6 instructions. Lanes below 12 then run 9 more, the rest run 4 more. Both paths serialize with no overhead. Report the following metric: useful lane-instructions.
A. 608
B. 188
C. 380
D. 288
~~~

### Question 40

~~~text
Which device is the target of native Ascend C operator development?
A. A host SATA controller
B. An Ethernet switch
C. Ascend AI processor
D. A CUDA-only streaming multiprocessor
~~~

### Question 41

~~~text
Lanes 0 to 31 read distinct shared words at 17 + lane*56. Word w maps to bank w % 32. Each bank supplies one word per round. Find the banks used.
A. 5
B. 32
C. 8
D. 4
~~~

### Question 42

~~~text
CFG entry C, only exit H. Edges C->V, W->R, V->L, R->T, T->W, V->F, R->H, L->T, F->T. For postdominance consider paths reaching the exit. Report the following metric: immediate dominator of T.
A. W
B. V
C. H
D. L
~~~

### Question 43

~~~text
An Ascend C kernel partitions a GlobalTensor into 5 disjoint consecutive slices, one per AI Core. Each slice contains 8 tiles of 128 elements, 4 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Find the element offset for core 3.
A. 1536
B. 512
C. 384
D. 3072
~~~

### Question 44

~~~text
In an ideal dynamic warp formation model with 32 lanes, which statements are true?
A. A group of 33 ready threads needs at least two warp issues for one common instruction.
B. Packing can reduce the number of unused lane slots.
C. Threads at the same next PC can be candidates for regrouping.
D. Packing cannot change the total number of active threads.
~~~

### Question 45

~~~text
One full warp executes if(lane < 21) { if(lane < 9) A(); else B(); } else C(); After the join, lanes below 3 return; all others call D(). Which of these claims are true?
A. Calls to B = 12
B. Calls to D = 29
C. Calls to A = 9
D. Calls to C = 11
~~~

### Question 46

~~~text
For an interior 4 by 18 output tile (width by height), stage the entire input rectangle with radius 3 on every side. Each float is 4 bytes. Report the following metric: staged elements.
A. 72
B. 240
C. 147
D. 960
~~~

### Question 47

~~~text
h is a host pointer and d a device pointer to 8-byte elements. Copy 721 elements from d+6 to h+9. Both buffers are large enough. What is the value for "cudaMemcpy byte count"?
A. 5816
B. 11536
C. 5768
D. 5840
~~~

### Question 48

~~~text
Lanes 0 to 24 read distinct shared words at 7 + lane*53. Word w maps to bank w % 32. Each bank supplies one word per round. Which of these claims are true?
A. Last lane bank ID = 31
B. Service rounds = 1
C. Unused banks = 7
D. Banks used = 1
~~~

### Question 49

~~~text
Where can values go when register pressure forces a spill in a CUDA kernel?
A. A new host process
B. The constant instruction stream
C. Another thread's private stack
D. Thread-local memory
~~~

### Question 50

~~~text
Compute A[11,5] times B[5,3] with direct dot products. Do not count additions to zero. Which of these claims are true?
A. Output elements = 33
B. Scalar additions = 33
C. Scalar multiplies = 165
D. Entries in matrix A = 33
~~~
