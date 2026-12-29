# GPU Architecture and Programming · Practice 04

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 128 KiB shared memory. A block uses 96 threads, 24 registers per thread and 26 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Find the registers allocated per block.
A. 1152
B. 2304
C. 3072
D. 24
~~~

### Question 2

~~~text
14 warps at one PC each have 28 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Report the following metric: active threads after regrouping.
A. 196
B. 392
C. 416
D. 42
~~~

### Question 3

~~~text
Cover a 795 by 143 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: threads launched.
A. 113920
B. 450
C. 113685
D. 115200
~~~

### Question 4

~~~text
A teaching SIMT stack starts with 19 entries. Each of 19 nested splits replaces the top with two paths and one join token. Then 14 entries are popped. Which statements hold?
A. Final depth = 43
B. Net increase from start to finish = 24
C. Peak depth = 38
D. New entries pushed before pops, counting all insertions = 57
~~~

### Question 5

~~~text
Signal [4, 17, 10, 8, 1], kernel [3, 4, 7]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Select the correct result for: output at index 0.
A. 150
B. 300
C. 31
D. 147
~~~

### Question 6

~~~text
A block streams 23 tiles through one shared buffer. Each tile has 11 words. Each word is loaded once globally then read by 10 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. What is the value for "shared word reads"?
A. 253
B. 2530
C. 2531
D. 5060
~~~

### Question 7

~~~text
Cover a 455 by 158 image with 16 by 16 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Report the following metric: threads launched.
A. 148480
B. 74240
C. 290
D. 71890
~~~

### Question 8

~~~text
An Ascend C kernel partitions a GlobalTensor into 26 disjoint consecutive slices, one per AI Core. Each slice contains 8 tiles of 64 elements, 2 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Find the bytes for two input tiles.
A. 224
B. 255
C. 256
D. 128
~~~

### Question 9

~~~text
Shared memory holds 2 independent arrays of 17 rows and 11 float32 columns. Each row is padded with 2 additional float32 values. Report the following metric: unpadded bytes across all arrays.
A. 1496
B. 1497
C. 2992
D. 1768
~~~

### Question 10

~~~text
For an interior 11 by 15 output tile (width by height), stage the entire input rectangle with radius 10 on every side. Each float is 4 bytes. Which statements hold?
A. Staged elements = 1085
B. Halo elements = 920
C. Staged input width = 31
D. Input bytes = 4340
~~~

### Question 11

~~~text
In a 1-D block of 192 threads, execute if (threadIdx.x % 10 < 8) f(); else g(); Warp width is 32. What is the value for "threads calling f"?
A. 155
B. 308
C. 38
D. 154
~~~

### Question 12

~~~text
Compute A[13,5] times B[5,4] with direct dot products. Do not count additions to zero. Select the correct result for: entries in matrix A.
A. 130
B. 66
C. 65
D. 260
~~~

### Question 13

~~~text
One full warp executes if(lane < 24) { if(lane < 11) A(); else B(); } else C(); After the join, lanes below 5 return; all others call D(). Report the following metric: calls to A.
A. 10
B. 6
C. 5
D. 11
~~~

### Question 14

~~~text
All 32 lanes run 10 instructions. Lanes below 19 then run 14 more, the rest run 4 more. Both paths serialize with no overhead. Select every valid conclusion.
A. Warp instructions issued = 24
B. Utilization in percent (floor) = 59
C. Useful lane-instructions = 638
D. Inactive lane slots = 258
~~~

### Question 15

~~~text
A device-to-host copy to pinned memory is queued with cudaMemcpyAsync. When is it safe to consume the copied data on the CPU?
A. As soon as the stream is created
B. Before the transfer is enqueued
C. After successful synchronization covering the copy
D. Immediately when the pointer is declared
~~~

### Question 16

~~~text
From a 128-byte aligned base, lanes 0 through 20 read one 4-byte global word each at byte offset 72 + 32*lane. Count distinct aligned 32-byte sectors. Identify the correct statements.
A. Distinct sectors = 21
B. Byte offset of final active lane = 712
C. Total sector bytes = 672
D. Useful percentage rounded down = 12
~~~

### Question 17

~~~text
A teaching SIMT stack starts with 14 entries. Each of 8 nested splits replaces the top with two paths and one join token. Then 8 entries are popped. Report the following metric: new entries pushed before pops, counting all insertions.
A. 24
B. 12
C. 16
D. 8
~~~

### Question 18

~~~text
A full warp reads the very same shared 32-bit word. What avoids a 32-way conflict on broadcast-capable hardware?
A. Broadcast
B. Host pinning
C. Predicate inversion
D. Register spilling
~~~

### Question 19

~~~text
Which source change may help the compiler scalarize a small thread-private array?
A. Replace all indices by unpredictable inputs
B. Require a separate global synchronization
C. Make its indices compile-time constants
D. Increase the array to a million entries
~~~

### Question 20

~~~text
A CFG has entry S and edges S to P, P to L, P to R, L to J, R to J, and J to exit T. Which statements hold?
A. L dominates J.
B. J postdominates P.
C. P dominates J.
D. R postdominates P.
~~~

### Question 21

~~~text
CFG entry E, only exit X. Edges H->B, H->K, G->B, Y->H, Y->G, K->Y, F->X, B->K, E->Y, K->F. For postdominance consider paths reaching the exit. Find the nodes with two outgoing edges.
A. 3
B. 10
C. 6
D. 1
~~~

### Question 22

~~~text
A grid uses 14 identical blocks, each with 395 threads. Each block independently allocates whole warps of 32 lanes. What is the value for "allocated warps across the grid"?
A. 182
B. 183
C. 364
D. 214
~~~

### Question 23

~~~text
From a 128-byte aligned base, lanes 0 through 23 read one 4-byte global word each at byte offset 36 + 32*lane. Count distinct aligned 32-byte sectors. Select every valid conclusion.
A. Distinct sectors = 8
B. Total sector bytes = 768
C. Byte offset of final active lane = 772
D. Useful percentage rounded down = 100
~~~

### Question 24

~~~text
Cover a 268 by 145 image with 16 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Report the following metric: threads launched.
A. 82688
B. 41345
C. 41344
D. 41376
~~~

### Question 25

~~~text
Lanes 0 to 19 read distinct shared words at 7 + lane*28. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "unused banks"?
A. 8
B. 24
C. 12
D. 0
~~~

### Question 26

~~~text
Lanes 0 to 31 read distinct shared words at 11 + lane*64. Word w maps to bank w % 32. Each bank supplies one word per round. Find the unused banks.
A. 32
B. 1
C. 31
D. 62
~~~

### Question 27

~~~text
One full warp executes if(lane < 26) { if(lane < 15) A(); else B(); } else C(); After the join, lanes below 8 return; all others call D(). Report the following metric: calls to A.
A. 8
B. 14
C. 15
D. 7
~~~

### Question 28

~~~text
Cover a 395 by 69 image with 16 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the threads launched.
A. 27255
B. 28801
C. 57600
D. 28800
~~~

### Question 29

~~~text
A block streams 14 tiles through one shared buffer. Each tile has 15 words. Each word is loaded once globally then read by 8 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Select every valid conclusion.
A. Barrier phases = 27
B. Shared word reads = 1680
C. Global reads saved vs uncached direct reads = 1470
D. Global word loads = 210
~~~

### Question 30

~~~text
Signal [17, 2, 8, 7, 16], kernel [7, 1, 3]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Report the following metric: output at index 0.
A. 145
B. 43
C. 27
D. 290
~~~

### Question 31

~~~text
CFG entry G, only exit P. Edges F->Z, N->P, L->E, Z->E, G->F, K->N, F->L, E->K, K->F. For postdominance consider paths reaching the exit. Report the following metric: nodes with two outgoing edges.
A. 2
B. 0
C. 9
D. 1
~~~

### Question 32

~~~text
From a 128-byte aligned base, lanes 0 through 2 read one 4-byte global word each at byte offset 24 + 32*lane. Count distinct aligned 32-byte sectors. Identify the correct statements.
A. Distinct sectors = 3
B. Byte offset of final active lane = 88
C. Total sector bytes = 96
D. Useful percentage rounded down = 12
~~~

### Question 33

~~~text
All 32 lanes run 8 instructions. Lanes below 19 then run 21 more, the rest run 5 more. Both paths serialize with no overhead. Report the following metric: warp instructions issued.
A. 34
B. 26
C. 35
D. 68
~~~

### Question 34

~~~text
A block streams 23 tiles through one shared buffer. Each tile has 5 words. Each word is loaded once globally then read by 5 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Which of these claims are true?
A. Barrier phases = 23
B. Shared word reads = 115
C. Global reads saved vs uncached direct reads = 460
D. Global word loads = 115
~~~

### Question 35

~~~text
What is the purpose of tiling data too large for a core's local buffer?
A. Convert the kernel to host code
B. Make global memory unbounded
C. Eliminate all arithmetic
D. Process bounded chunks that fit locally
~~~

### Question 36

~~~text
A branch varies between warps but is uniform within each warp. How much intra-warp divergence does this branch introduce?
A. None
B. One split per lane
C. One split per warp
D. One split per block
~~~

### Question 37

~~~text
h is a host pointer and d a device pointer to 8-byte elements. Copy 444 elements from h+12 to d+4. Both buffers are large enough. Select every valid conclusion.
A. Source byte offset = 96
B. Elements in the interval being copied = 456
C. Destination byte offset = 3552
D. CudaMemcpy byte count = 3552
~~~

### Question 38

~~~text
Only lanes 8 through 30 inclusive participate in a 32-lane warp. Predicate P is lane % 10 == 9. Bit j represents lane j. Which of these claims are true?
A. Active lanes failing P = 20
B. Lanes taking P = 3
C. Lowest lane ID satisfying P among participants = 9
D. True-path mask as an unsigned integer = 537395712
~~~

### Question 39

~~~text
A dense float32 matrix has 22 rows and 19 columns. Locate entry (20,8) in zero-based indexing. Identify the correct statements.
A. Row-major byte offset = 1552
B. Column-major element offset = 196
C. Row-major element offset = 388
D. Matrix size in bytes = 1672
~~~

### Question 40

~~~text
Lanes 0 to 18 read distinct shared words at 3 + lane*44. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "unused banks"?
A. 24
B. 8
C. 32
D. 0
~~~

### Question 41

~~~text
CFG entry L, only exit K. Edges Z->K, H->J, H->A, A->Z, J->A, L->G, E->J, G->H, A->G, G->E. For postdominance consider paths reaching the exit. What is the value for "nodes with two outgoing edges"?
A. 10
B. 6
C. 4
D. 3
~~~

### Question 42

~~~text
A teaching SIMT stack starts with 15 entries. Each of 10 nested splits replaces the top with two paths and one join token. Then 3 entries are popped. Find the new entries pushed before pops, counting all insertions.
A. 35
B. 60
C. 20
D. 30
~~~

### Question 43

~~~text
A CUDA block is dim3(20,15,1). Inspect thread (1,1,0). Count 32-lane warps with x varying fastest, using zero-based indices. Find the warp index.
A. 21
B. 0
C. 1
D. 32
~~~

### Question 44

~~~text
Compute A[11,17] times B[17,11] with direct dot products. Do not count additions to zero. Find the entries in matrix A.
A. 374
B. 219
C. 187
D. 188
~~~

### Question 45

~~~text
An SM supports 2048 threads, 16 blocks, 65536 registers and 96 KiB shared memory. A block uses 96 threads, 48 registers per thread and 20 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Report the following metric: registers allocated per block.
A. 2304
B. 3072
C. 48
D. 4608
~~~

### Question 46

~~~text
CFG entry M, only exit L. Edges W->V, A->W, M->A, A->H, C->A, V->C, R->L, C->R, H->V. For postdominance consider paths reaching the exit. Which of these claims are true?
A. Immediate dominator of C = A
B. Back edges (target dominates source) = 1
C. Immediate postdominator of V = C
D. Nodes with two outgoing edges = 2
~~~

### Question 47

~~~text
In a 1-D block of 160 threads, execute if (threadIdx.x % 11 < 10) f(); else g(); Warp width is 32. Report the following metric: threads calling f.
A. 14
B. 146
C. 73
D. 292
~~~

### Question 48

~~~text
A grid uses 25 identical blocks, each with 120 threads. Each block independently allocates whole warps of 32 lanes. Select the correct result for: allocated warps across the grid.
A. 132
B. 101
C. 100
D. 200
~~~

### Question 49

~~~text
Each of 96 threads has its own 9-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Find the total private array elements allocated.
A. 3456
B. 1728
C. 865
D. 864
~~~

### Question 50

~~~text
Cover a 340 by 150 image with 8 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Which of these claims are true?
A. Threads in the bottom-right block that skip work = 40
B. Threads launched = 817
C. Valid threads in the bottom-right block = 24
D. Blocks launched = 52288
~~~
