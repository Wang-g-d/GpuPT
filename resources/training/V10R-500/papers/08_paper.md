# GPU Architecture and Programming · Practice 08

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
Only lanes 6 through 26 inclusive participate in a 32-lane warp. Predicate P is lane % 5 == 2. Bit j represents lane j. Report the following metric: lowest lane ID satisfying P among participants.
A. 7
B. 22
C. 8
D. 14
~~~

### Question 2

~~~text
An Ascend C kernel partitions a GlobalTensor into 12 disjoint consecutive slices, one per AI Core. Each slice contains 14 tiles of 32 elements, 4 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Find the bytes for two input tiles.
A. 257
B. 256
C. 128
D. 512
~~~

### Question 3

~~~text
Cover a 752 by 206 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Report the following metric: blocks launched.
A. 1248
B. 605
C. 625
D. 624
~~~

### Question 4

~~~text
CFG entry M, only exit D. Edges C->R, M->C, J->P, N->C, N->W, C->J, R->P, W->D, W->P, P->N. For postdominance consider paths reaching the exit. What is the value for "nodes with two outgoing edges"?
A. 10
B. 6
C. 3
D. 2
~~~

### Question 5

~~~text
4 warps at one PC each have 7 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Which statements hold?
A. Warps after packing = 1
B. Warp issues saved per instruction = 3
C. Unused slots after packing = 4
D. Active threads after regrouping = 28
~~~

### Question 6

~~~text
Only lanes 5 through 19 inclusive participate in a 32-lane warp. Predicate P is lane % 6 == 3. Bit j represents lane j. Select every valid conclusion.
A. Lowest lane ID satisfying P among participants = 9
B. True-path mask as an unsigned integer = 33280
C. Active lanes failing P = 13
D. Lanes taking P = 6
~~~

### Question 7

~~~text
h is a host pointer and d a device pointer to 2-byte elements. Copy 81 elements from h+4 to d+4. Both buffers are large enough. What is the value for "elements in the interval being copied"?
A. 85
B. 81
C. 82
D. 162
~~~

### Question 8

~~~text
Lanes 0 to 20 read distinct shared words at 8 + lane*48. Word w maps to bank w % 32. Each bank supplies one word per round. Which of these claims are true?
A. Service rounds = 2
B. Last lane bank ID = 24
C. Banks used = 2
D. Unused banks = 30
~~~

### Question 9

~~~text
Lanes 0 to 21 read distinct shared words at 16 + lane*6. Word w maps to bank w % 32. Each bank supplies one word per round. Report the following metric: unused banks.
A. 16
B. 32
C. 0
D. 8
~~~

### Question 10

~~~text
For an interior 13 by 19 output tile (width by height), stage the entire input rectangle with radius 6 on every side. Each float is 4 bytes. Which statements hold?
A. Input bytes = 3100
B. Halo elements = 775
C. Staged input width = 19
D. Staged elements = 775
~~~

### Question 11

~~~text
Compute A[7,5] times B[5,6] with direct dot products. Do not count additions to zero. Report the following metric: entries in matrix A.
A. 35
B. 70
C. 42
D. 36
~~~

### Question 12

~~~text
Cover a 95 by 126 image with 8 by 16 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Identify the correct statements.
A. Valid threads in the bottom-right block = 98
B. Blocks launched = 12288
C. Threads in the bottom-right block that skip work = 30
D. Unused threads = 318
~~~

### Question 13

~~~text
An SM supports 2048 threads, 16 blocks, 65536 registers and 128 KiB shared memory. A block uses 320 threads, 24 registers per thread and 18 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Which of these claims are true?
A. Resident warps = 60
B. Resident blocks = 6
C. Occupancy in percent rounded down = 93
D. Registers allocated per block = 7680
~~~

### Question 14

~~~text
In an Ascend C pipeline, which step moves a tile from global memory into local storage?
A. CopyIn
B. CopyOut
C. FreeTensor
D. DeQue alone
~~~

### Question 15

~~~text
9 warps at one PC each have 26 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Report the following metric: active threads after regrouping.
A. 117
B. 35
C. 234
D. 256
~~~

### Question 16

~~~text
CFG entry H, only exit P. Edges N->J, L->X, A->X, R->P, R->X, X->N, N->R, H->J, J->L, J->A. For postdominance consider paths reaching the exit. Select every valid conclusion.
A. Immediate postdominator of L = H
B. Immediate dominator of L = J
C. Back edges (target dominates source) = 10
D. Nodes with two outgoing edges = 3
~~~

### Question 17

~~~text
From a 128-byte aligned base, lanes 0 through 11 read one 4-byte global word each at byte offset 92 + 24*lane. Count distinct aligned 32-byte sectors. What is the value for "byte offset of final active lane"?
A. 92
B. 712
C. 380
D. 356
~~~

### Question 18

~~~text
All 32 lanes run 7 instructions. Lanes below 13 then run 19 more, the rest run 17 more. Both paths serialize with no overhead. Select the correct result for: warp instructions issued.
A. 44
B. 86
C. 43
D. 36
~~~

### Question 19

~~~text
A dense float32 matrix has 21 rows and 7 columns. Locate entry (5,6) in zero-based indexing. Select the correct result for: matrix size in bytes.
A. 84
B. 588
C. 28
D. 147
~~~

### Question 20

~~~text
A grid uses 5 identical blocks, each with 258 threads. Each block independently allocates whole warps of 32 lanes. Report the following metric: idle slots across the grid.
A. 182
B. 150
C. 300
D. 151
~~~

### Question 21

~~~text
CFG entry T, only exit U. Edges X->Y, N->H, F->H, M->U, M->F, N->F, H->X, T->X, Y->F, H->M, X->N. For postdominance consider paths reaching the exit. What is the value for "nodes with two outgoing edges"?
A. 11
B. 4
C. 5
D. 8
~~~

### Question 22

~~~text
Each of 192 threads has its own 19-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Report the following metric: total private array elements allocated.
A. 14592
B. 192
C. 3648
D. 19
~~~

### Question 23

~~~text
Cover a 489 by 92 image with 8 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the blocks launched.
A. 744
B. 372
C. 74
D. 702
~~~

### Question 24

~~~text
Cover a 738 by 23 image with 8 by 16 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: blocks launched.
A. 132
B. 372
C. 95
D. 186
~~~

### Question 25

~~~text
From a 128-byte aligned base, lanes 0 through 5 read one 4-byte global word each at byte offset 36 + 4*lane. Count distinct aligned 32-byte sectors. Find the byte offset of final active lane.
A. 56
B. 60
C. 36
D. 14
~~~

### Question 26

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 64 KiB shared memory. A block uses 192 threads, 24 registers per thread and 20 KiB shared memory. Warp width 32. Ignore rounding and all other limits. What is the value for "registers allocated per block"?
A. 4607
B. 24
C. 2304
D. 4608
~~~

### Question 27

~~~text
One full warp executes if(lane < 31) { if(lane < 12) A(); else B(); } else C(); After the join, lanes below 8 return; all others call D(). Select the correct result for: calls to A.
A. 4
B. 12
C. 31
D. 8
~~~

### Question 28

~~~text
A dense float32 matrix has 6 rows and 4 columns. Locate entry (2,1) in zero-based indexing. Select every valid conclusion.
A. Row-major element offset = 9
B. Column-major element offset = 8
C. Row-major byte offset = 36
D. Matrix size in bytes = 24
~~~

### Question 29

~~~text
Compute A[24,15] times B[15,11] with direct dot products. Do not count additions to zero. Which statements hold?
A. Output elements = 360
B. Scalar additions = 3696
C. Entries in matrix A = 264
D. Scalar multiplies = 3960
~~~

### Question 30

~~~text
A block streams 4 tiles through one shared buffer. Each tile has 13 words. Each word is loaded once globally then read by 8 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Which of these claims are true?
A. Barrier phases = 7
B. Shared word reads = 416
C. Global word loads = 52
D. Global reads saved vs uncached direct reads = 364
~~~

### Question 31

~~~text
A CUDA block is dim3(13,16,1). Inspect thread (9,12,0). Count 32-lane warps with x varying fastest, using zero-based indices. Find the warp index.
A. 12
B. 5
C. 9
D. 2
~~~

### Question 32

~~~text
A pointer d is device memory and h is ordinary host memory. Which explicit direction copies results from d to h?
A. cudaMemcpyDeviceToDevice
B. cudaMemcpyHostToHost
C. cudaMemcpyHostToDevice
D. cudaMemcpyDeviceToHost
~~~

### Question 33

~~~text
A block streams 8 tiles through one shared buffer. Each tile has 8 words. Each word is loaded once globally then read by 8 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. What is the value for "shared word reads"?
A. 256
B. 512
C. 1024
D. 64
~~~

### Question 34

~~~text
Signal [11, 14, 8, 12, 13], kernel [4, 3, 5]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Find the output at index 1.
A. 142
B. 280
C. 133
D. 140
~~~

### Question 35

~~~text
CFG entry Y, only exit Z. Edges M->C, D->C, F->A, T->D, C->F, A->C, T->M, Y->T, F->T, A->Z, M->F. For postdominance consider paths reaching the exit. Select the correct result for: nodes with two outgoing edges.
A. 4
B. 1
C. 11
D. 2
~~~

### Question 36

~~~text
Lanes 0 to 26 read distinct shared words at 20 + lane*11. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "unused banks"?
A. 2
B. 4
C. 0
D. 5
~~~

### Question 37

~~~text
All 32 lanes run 11 instructions. Lanes below 25 then run 24 more, the rest run 16 more. Both paths serialize with no overhead. Select the correct result for: warp instructions issued.
A. 52
B. 102
C. 40
D. 51
~~~

### Question 38

~~~text
In a 1-D block of 96 threads, execute if (threadIdx.x % 5 < 2) f(); else g(); Warp width is 32. What is the value for "threads calling g"?
A. 19
B. 39
C. 57
D. 28
~~~

### Question 39

~~~text
A block has several warps. Which identifier is shared by all of its threads?
A. blockIdx.x
B. linear thread rank
C. lane ID
D. threadIdx.x in a 1-D block
~~~

### Question 40

~~~text
A CUDA block is dim3(11,14,1). Inspect thread (5,10,0). Count 32-lane warps with x varying fastest, using zero-based indices. Which statements hold?
A. Warps allocated to the block = 11
B. Linear thread rank = 115
C. Lane ID = 19
D. Warp index = 5
~~~

### Question 41

~~~text
A block streams 16 tiles through one shared buffer. Each tile has 15 words. Each word is loaded once globally then read by 9 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Which of these claims are true?
A. Barrier phases = 31
B. Shared word reads = 144
C. Global reads saved vs uncached direct reads = 1920
D. Global word loads = 240
~~~

### Question 42

~~~text
Cover a 603 by 47 image with 8 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the blocks launched.
A. 488
B. 456
C. 912
D. 457
~~~

### Question 43

~~~text
A teaching SIMT stack starts with 8 entries. Each of 3 nested splits replaces the top with two paths and one join token. Then 1 entries are popped. Select the correct result for: new entries pushed before pops, counting all insertions.
A. 4
B. 6
C. 3
D. 9
~~~

### Question 44

~~~text
From a 128-byte aligned base, lanes 0 through 4 read one 4-byte global word each at byte offset 40 + 20*lane. Count distinct aligned 32-byte sectors. What is the value for "byte offset of final active lane"?
A. 140
B. 120
C. 121
D. 240
~~~

### Question 45

~~~text
CFG entry R, only exit M. Edges X->K, X->J, J->E, K->E, N->M, R->X, H->X, E->H, H->N, N->E. For postdominance consider paths reaching the exit. Find the nodes with two outgoing edges.
A. 6
B. 4
C. 3
D. 10
~~~

### Question 46

~~~text
5 warps at one PC each have 25 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Which statements hold?
A. Warp issues saved per instruction = 3
B. Unused slots after packing = 3
C. Warps after packing = 4
D. Active threads after regrouping = 125
~~~

### Question 47

~~~text
Shared memory holds 5 independent arrays of 12 rows and 17 float32 columns. Each row is padded with 1 additional float32 values. Identify the correct statements.
A. Padding bytes in total = 240
B. Unpadded bytes across all arrays = 4080
C. Bytes for all arrays = 4320
D. Row stride in bytes = 72
~~~

### Question 48

~~~text
A teaching SIMT stack starts with 24 entries. Each of 11 nested splits replaces the top with two paths and one join token. Then 3 entries are popped. Report the following metric: new entries pushed before pops, counting all insertions.
A. 33
B. 46
C. 22
D. 66
~~~

### Question 49

~~~text
A thread-private array is placed in CUDA local memory. Who owns its logical instance?
A. One thread
B. One grid
C. All threads in a block
D. All host processes
~~~

### Question 50

~~~text
Lanes 0 to 31 read distinct shared words at 6 + lane*19. Word w maps to bank w % 32. Each bank supplies one word per round. Select the correct result for: unused banks.
A. 0
B. 4
C. 32
D. 1
~~~
