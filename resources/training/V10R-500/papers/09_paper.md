# GPU Architecture and Programming · Practice 09

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
Cover a 922 by 64 image with 16 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. What is the value for "threads launched"?
A. 59392
B. 59008
C. 118784
D. 59393
~~~

### Question 2

~~~text
CFG entry X, only exit U. Edges Y->E, A->E, N->A, N->Y, X->N, G->U, A->W, G->E, W->G, E->W. For postdominance consider paths reaching the exit. Select the correct result for: immediate dominator of N.
A. A
B. G
C. E
D. X
~~~

### Question 3

~~~text
18 warps at one PC each have 8 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Which statements hold?
A. Warps after packing = 5
B. Active threads after regrouping = 26
C. Unused slots after packing = 24
D. Warp issues saved per instruction = 13
~~~

### Question 4

~~~text
Shared memory holds 6 independent arrays of 26 rows and 17 float32 columns. Each row is padded with 1 additional float32 values. Select the correct result for: bytes for all arrays.
A. 11232
B. 11264
C. 11233
D. 22464
~~~

### Question 5

~~~text
Cover a 147 by 107 image with 16 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select every valid conclusion.
A. Threads in the bottom-right block that skip work = 1551
B. Blocks launched = 245
C. Threads launched = 17280
D. Valid threads in the bottom-right block = 9
~~~

### Question 6

~~~text
A block streams 6 tiles through one shared buffer. Each tile has 11 words. Each word is loaded once globally then read by 2 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Find the barrier phases.
A. 11
B. 22
C. 12
D. 6
~~~

### Question 7

~~~text
Lanes 0 to 22 read distinct shared words at 11 + lane*9. Word w maps to bank w % 32. Each bank supplies one word per round. Which of these claims are true?
A. Service rounds = 1
B. Last lane bank ID = 17
C. Banks used = 1
D. Unused banks = 9
~~~

### Question 8

~~~text
One full warp executes if(lane < 31) { if(lane < 12) A(); else B(); } else C(); After the join, lanes below 1 return; all others call D(). Find the calls to B.
A. 23
B. 20
C. 31
D. 19
~~~

### Question 9

~~~text
All 32 lanes run 3 instructions. Lanes below 25 then run 8 more, the rest run 14 more. Both paths serialize with no overhead. Select the correct result for: useful lane-instructions.
A. 394
B. 298
C. 393
D. 197
~~~

### Question 10

~~~text
In a 1-D block of 160 threads, execute if (threadIdx.x % 2 < 1) f(); else g(); Warp width is 32. Select the correct result for: threads calling f in the last warp.
A. 16
B. 17
C. 32
D. 1
~~~

### Question 11

~~~text
Signal [6, 11, 15, 9, 4], kernel [3, 5, 6]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Report the following metric: output at index 2.
A. 147
B. 28
C. 114
D. 163
~~~

### Question 12

~~~text
For an interior 22 by 16 output tile (width by height), stage the entire input rectangle with radius 10 on every side. Each float is 4 bytes. Identify the correct statements.
A. Halo elements = 1160
B. Input bytes = 6048
C. Staged input width = 22
D. Staged elements = 6048
~~~

### Question 13

~~~text
14 warps at one PC each have 25 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Report the following metric: warps after packing.
A. 12
B. 11
C. 22
D. 14
~~~

### Question 14

~~~text
Lanes 0 to 31 read distinct shared words at 13 + lane*15. Word w maps to bank w % 32. Each bank supplies one word per round. Find the banks used.
A. 15
B. 1
C. 32
D. 16
~~~

### Question 15

~~~text
A block streams 18 tiles through one shared buffer. Each tile has 12 words. Each word is loaded once globally then read by 3 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Find the barrier phases.
A. 35
B. 34
C. 17
D. 18
~~~

### Question 16

~~~text
An Ascend C kernel partitions a GlobalTensor into 22 disjoint consecutive slices, one per AI Core. Each slice contains 7 tiles of 32 elements, 2 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Select the correct result for: element offset for core 7.
A. 1600
B. 1568
C. 1569
D. 3136
~~~

### Question 17

~~~text
CFG entry P, only exit C. Edges P->A, R->L, A->G, L->C, A->X, F->R, X->F, G->F, L->F. For postdominance consider paths reaching the exit. What is the value for "immediate dominator of F"?
A. R
B. X
C. A
D. C
~~~

### Question 18

~~~text
From a 128-byte aligned base, lanes 0 through 10 read one 4-byte global word each at byte offset 28 + 24*lane. Count distinct aligned 32-byte sectors. Find the distinct sectors.
A. 6
B. 9
C. 2
D. 11
~~~

### Question 19

~~~text
A CUDA block is dim3(6,14,1). Inspect thread (5,1,0). Count 32-lane warps with x varying fastest, using zero-based indices. Which statements hold?
A. Linear thread rank = 11
B. Warps allocated to the block = 3
C. Lane ID = 11
D. Warp index = 0
~~~

### Question 20

~~~text
A dense float32 matrix has 9 rows and 11 columns. Locate entry (4,2) in zero-based indexing. Select the correct result for: row-major element offset.
A. 38
B. 26
C. 46
D. 22
~~~

### Question 21

~~~text
Signal [9, 6, 15, 5, 18], kernel [2, 7, 1]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Report the following metric: output at index 2.
A. 166
B. 86
C. 75
D. 83
~~~

### Question 22

~~~text
Cover a 525 by 107 image with 32 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. What is the value for "threads launched"?
A. 117504
B. 58752
C. 58753
D. 58784
~~~

### Question 23

~~~text
Lanes 0 to 15 read distinct shared words at 12 + lane*47. Word w maps to bank w % 32. Each bank supplies one word per round. Find the banks used.
A. 1
B. 32
C. 8
D. 16
~~~

### Question 24

~~~text
A CUDA block is dim3(25,8,1). Inspect thread (6,1,0). Count 32-lane warps with x varying fastest, using zero-based indices. Which of these claims are true?
A. Linear thread rank = 31
B. Lane ID = 31
C. Warp index = 0
D. Warps allocated to the block = 7
~~~

### Question 25

~~~text
In a 1-D block of 64 threads, execute if (threadIdx.x % 5 < 2) f(); else g(); Warp width is 32. Find the threads calling f in the last warp.
A. 14
B. 6
C. 2
D. 12
~~~

### Question 26

~~~text
From a 128-byte aligned base, lanes 0 through 5 read one 4-byte global word each at byte offset 40 + 36*lane. Count distinct aligned 32-byte sectors. Find the distinct sectors.
A. 6
B. 5
C. 3
D. 1
~~~

### Question 27

~~~text
h is a host pointer and d a device pointer to 8-byte elements. Copy 485 elements from h+15 to d+5. Both buffers are large enough. What is the value for "cudaMemcpy byte count"?
A. 4000
B. 3880
C. 485
D. 3920
~~~

### Question 28

~~~text
A teaching SIMT stack starts with 9 entries. Each of 5 nested splits replaces the top with two paths and one join token. Then 2 entries are popped. Select every valid conclusion.
A. New entries pushed before pops, counting all insertions = 15
B. Net increase from start to finish = 8
C. Final depth = 22
D. Peak depth = 19
~~~

### Question 29

~~~text
Cover a 506 by 145 image with 16 by 16 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. What is the value for "threads launched"?
A. 73370
B. 320
C. 81920
D. 163840
~~~

### Question 30

~~~text
A dense float32 matrix has 8 rows and 10 columns. Locate entry (6,3) in zero-based indexing. Select the correct result for: row-major element offset.
A. 95
B. 64
C. 63
D. 126
~~~

### Question 31

~~~text
An SM supports 2048 threads, 16 blocks, 65536 registers and 64 KiB shared memory. A block uses 256 threads, 16 registers per thread and 24 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Which of these claims are true?
A. Resident warps = 2
B. Occupancy in percent rounded down = 25
C. Registers allocated per block = 4096
D. Resident blocks = 16
~~~

### Question 32

~~~text
Only lanes 5 through 29 inclusive participate in a 32-lane warp. Predicate P is lane % 8 == 4. Bit j represents lane j. What is the value for "true-path mask as an unsigned integer"?
A. 3
B. 134744064
C. 269488128
D. 269488127
~~~

### Question 33

~~~text
An Ascend C kernel partitions a GlobalTensor into 9 disjoint consecutive slices, one per AI Core. Each slice contains 12 tiles of 32 elements, 2 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Find the element offset for core 6.
A. 4608
B. 224
C. 192
D. 2304
~~~

### Question 34

~~~text
CFG entry J, only exit Z. Edges J->U, U->M, E->F, C->N, M->E, M->N, N->E, F->Z, U->C, F->N. For postdominance consider paths reaching the exit. Find the immediate dominator of N.
A. C
B. U
C. J
D. F
~~~

### Question 35

~~~text
From a 128-byte aligned base, lanes 0 through 2 read one 4-byte global word each at byte offset 64 + 20*lane. Count distinct aligned 32-byte sectors. Select the correct result for: distinct sectors.
A. 5
B. 1
C. 3
D. 2
~~~

### Question 36

~~~text
A teaching SIMT stack starts with 11 entries. Each of 11 nested splits replaces the top with two paths and one join token. Then 7 entries are popped. Which statements hold?
A. Peak depth = 33
B. Final depth = 26
C. New entries pushed before pops, counting all insertions = 33
D. Net increase from start to finish = 15
~~~

### Question 37

~~~text
A grid uses 4 identical blocks, each with 619 threads. Each block independently allocates whole warps of 32 lanes. What is the value for "fully populated warps across the grid"?
A. 77
B. 76
C. 80
D. 152
~~~

### Question 38

~~~text
Lanes 0 to 31 read distinct shared words at 10 + lane*39. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "banks used"?
A. 32
B. 31
C. 1
D. 16
~~~

### Question 39

~~~text
CFG entry J, only exit W. Edges C->V, P->Z, J->T, V->P, T->C, Z->V, Z->W, N->V, T->N. For postdominance consider paths reaching the exit. Select the correct result for: immediate dominator of Z.
A. C
B. P
C. T
D. V
~~~

### Question 40

~~~text
A teaching SIMT stack starts with 3 entries. Each of 13 nested splits replaces the top with two paths and one join token. Then 13 entries are popped. Identify the correct statements.
A. Peak depth = 29
B. Net increase from start to finish = 13
C. Final depth = 3
D. New entries pushed before pops, counting all insertions = 26
~~~

### Question 41

~~~text
One full warp executes if(lane < 27) { if(lane < 11) A(); else B(); } else C(); After the join, lanes below 4 return; all others call D(). Which statements hold?
A. Calls to D = 28
B. Calls to B = 16
C. Calls to C = 21
D. Calls to A = 7
~~~

### Question 42

~~~text
Each of 96 threads has its own 9-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Select the correct result for: combined array bytes.
A. 3456
B. 6912
C. 36
D. 864
~~~

### Question 43

~~~text
CFG entry M, only exit H. Edges F->X, X->L, D->X, G->X, D->H, M->U, L->D, U->F, U->G. For postdominance consider paths reaching the exit. Select every valid conclusion.
A. Nodes with two outgoing edges = 1
B. Back edges (target dominates source) = 1
C. Immediate postdominator of G = F
D. Immediate dominator of G = U
~~~

### Question 44

~~~text
Compute A[16,17] times B[17,5] with direct dot products. Do not count additions to zero. Select the correct result for: scalar multiplies.
A. 1360
B. 1280
C. 80
D. 272
~~~

### Question 45

~~~text
Cover a 956 by 155 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the threads launched.
A. 299520
B. 149761
C. 149760
D. 149792
~~~

### Question 46

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 128 KiB shared memory. A block uses 96 threads, 48 registers per thread and 7 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Select the correct result for: resident blocks.
A. 18
B. 14
C. 28
D. 16
~~~

### Question 47

~~~text
Lanes 0 to 14 read distinct shared words at 14 + lane*34. Word w maps to bank w % 32. Each bank supplies one word per round. Which of these claims are true?
A. Service rounds = 15
B. Last lane bank ID = 10
C. Banks used = 15
D. Unused banks = 17
~~~

### Question 48

~~~text
h is a host pointer and d a device pointer to 8-byte elements. Copy 380 elements from d+6 to h+4. Both buffers are large enough. Select every valid conclusion.
A. Elements in the interval being copied = 380
B. Destination byte offset = 32
C. Source byte offset = 48
D. CudaMemcpy byte count = 3040
~~~

### Question 49

~~~text
Each of 128 threads has its own 14-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Find the combined array bytes.
A. 56
B. 7168
C. 512
D. 1792
~~~

### Question 50

~~~text
A grid uses 8 identical blocks, each with 372 threads. Each block independently allocates whole warps of 32 lanes. Report the following metric: fully populated warps across the grid.
A. 11
B. 88
C. 93
D. 96
~~~
