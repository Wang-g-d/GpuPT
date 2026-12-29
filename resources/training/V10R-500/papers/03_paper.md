# GPU Architecture and Programming · Practice 03

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
After the consumer has finished using a dequeued Ascend C tensor, what releases its queue storage for reuse?
A. FreeTensor
B. GetBlockIdx
C. SetGlobalBuffer
D. InitBuffer on every iteration
~~~

### Question 2

~~~text
Shared memory holds 8 independent arrays of 17 rows and 5 float32 columns. Each row is padded with 6 additional float32 values. Select the correct result for: row stride in bytes.
A. 44
B. 20
C. 88
D. 11
~~~

### Question 3

~~~text
In a 1-D block of 160 threads, execute if (threadIdx.x % 7 < 1) f(); else g(); Warp width is 32. Find the threads calling f in the last warp.
A. 2
B. 4
C. 1
D. 5
~~~

### Question 4

~~~text
One full warp executes if(lane < 20) { if(lane < 15) A(); else B(); } else C(); After the join, lanes below 3 return; all others call D(). Select every valid conclusion.
A. Calls to C = 12
B. Calls to B = 15
C. Calls to A = 15
D. Calls to D = 12
~~~

### Question 5

~~~text
Signal [4, 2, 18, 12, 11], kernel [6, 1, 2]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Select the correct result for: output at index 2.
A. 284
B. 62
C. 142
D. 143
~~~

### Question 6

~~~text
From a 128-byte aligned base, lanes 0 through 13 read one 4-byte global word each at byte offset 60 + 16*lane. Count distinct aligned 32-byte sectors. Find the useful percentage rounded down.
A. 100
B. 10
C. 21
D. 25
~~~

### Question 7

~~~text
Shared memory holds 5 independent arrays of 19 rows and 3 float32 columns. Each row is padded with 3 additional float32 values. What is the value for "row stride in bytes"?
A. 6
B. 12
C. 48
D. 24
~~~

### Question 8

~~~text
A grid uses 4 identical blocks, each with 287 threads. Each block independently allocates whole warps of 32 lanes. What is the value for "fully populated warps across the grid"?
A. 64
B. 36
C. 35
D. 32
~~~

### Question 9

~~~text
A CUDA application copies n float32 values from host h to device d. Which statements are correct for the ordinary synchronous cudaMemcpy call?
A. The destination pointer is d.
B. The explicit transfer direction is cudaMemcpyHostToDevice.
C. The byte count is four times n.
D. The source pointer is h.
~~~

### Question 10

~~~text
What distinguishes an immediate dominator from other strict dominators?
A. It is the closest strict dominator
B. It must be the entry
C. It must be a loop header
D. It always has two successors
~~~

### Question 11

~~~text
One shared tile buffer is reused. What prevents a fast warp overwriting data still needed by another warp?
A. A larger grid
B. Padding one column
C. A block barrier after consumption
D. A private pointer alias
~~~

### Question 12

~~~text
Cover a 715 by 63 image with 16 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: blocks launched.
A. 720
B. 351
C. 360
D. 361
~~~

### Question 13

~~~text
One full warp executes if(lane < 27) { if(lane < 14) A(); else B(); } else C(); After the join, lanes below 4 return; all others call D(). What is the value for "calls to D"?
A. 29
B. 5
C. 28
D. 32
~~~

### Question 14

~~~text
Cover a 225 by 119 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Which statements hold?
A. Blocks launched = 120
B. Unused threads = 3945
C. Threads launched = 26775
D. Threads in the bottom-right block that skip work = 249
~~~

### Question 15

~~~text
A CUDA block is dim3(24,14,1). Inspect thread (23,1,0). Count 32-lane warps with x varying fastest, using zero-based indices. Report the following metric: warps allocated to the block.
A. 5
B. 11
C. 7
D. 10
~~~

### Question 16

~~~text
14 warps at one PC each have 14 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Which statements hold?
A. Active threads after regrouping = 448
B. Warp issues saved per instruction = 7
C. Unused slots after packing = 28
D. Warps after packing = 196
~~~

### Question 17

~~~text
Lanes 0 to 31 read distinct shared words at 20 + lane*45. Word w maps to bank w % 32. Each bank supplies one word per round. Report the following metric: last lane bank ID.
A. 1
B. 7
C. 3
D. 6
~~~

### Question 18

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 96 KiB shared memory. A block uses 192 threads, 40 registers per thread and 26 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Find the occupancy in percent rounded down.
A. 12
B. 18
C. 100
D. 37
~~~

### Question 19

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 64 KiB shared memory. A block uses 64 threads, 40 registers per thread and 24 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Identify the correct statements.
A. Resident warps = 4
B. Registers allocated per block = 2560
C. Occupancy in percent rounded down = 8
D. Resident blocks = 2
~~~

### Question 20

~~~text
A teaching SIMT stack starts with 11 entries. Each of 5 nested splits replaces the top with two paths and one join token. Then 5 entries are popped. Find the net increase from start to finish.
A. 4
B. 2
C. 0
D. 5
~~~

### Question 21

~~~text
For an interior 4 by 3 output tile (width by height), stage the entire input rectangle with radius 2 on every side. Each float is 4 bytes. What is the value for "input bytes"?
A. 56
B. 48
C. 120
D. 224
~~~

### Question 22

~~~text
A grid uses 23 identical blocks, each with 414 threads. Each block independently allocates whole warps of 32 lanes. Find the fully populated warps across the grid.
A. 12
B. 297
C. 276
D. 299
~~~

### Question 23

~~~text
Shared memory holds 4 independent arrays of 24 rows and 11 float32 columns. Each row is padded with 4 additional float32 values. Which of these claims are true?
A. Unpadded bytes across all arrays = 4224
B. Padding bytes in total = 1536
C. Bytes for all arrays = 5760
D. Row stride in bytes = 16
~~~

### Question 24

~~~text
Cover a 168 by 182 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the blocks launched.
A. 955
B. 966
C. 67
D. 483
~~~

### Question 25

~~~text
From a 128-byte aligned base, lanes 0 through 12 read one 4-byte global word each at byte offset 68 + 4*lane. Count distinct aligned 32-byte sectors. Which statements hold?
A. Total sector bytes = 64
B. Distinct sectors = 1
C. Byte offset of final active lane = 68
D. Useful percentage rounded down = 81
~~~

### Question 26

~~~text
CFG entry B, only exit U. Edges F->R, B->M, H->F, R->U, Y->F, M->Y, R->H, A->H, Y->H, M->A. For postdominance consider paths reaching the exit. Select the correct result for: back edges (target dominates source).
A. 10
B. 8
C. 0
D. 3
~~~

### Question 27

~~~text
Lanes 0 to 14 read distinct shared words at 11 + lane*9. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "last lane bank ID"?
A. 18
B. 8
C. 9
D. 4
~~~

### Question 28

~~~text
Only lanes 9 through 24 inclusive participate in a 32-lane warp. Predicate P is lane % 10 == 1. Bit j represents lane j. Identify the correct statements.
A. Lanes taking P = 3
B. Lowest lane ID satisfying P among participants = 11
C. True-path mask as an unsigned integer = 2099200
D. Active lanes failing P = 14
~~~

### Question 29

~~~text
CFG entry A, only exit M. Edges D->F, J->Y, K->Y, D->J, A->D, Y->L, J->L, F->Y, K->M, L->K. For postdominance consider paths reaching the exit. Find the back edges (target dominates source).
A. 10
B. 3
C. 8
D. 0
~~~

### Question 30

~~~text
A block streams 17 tiles through one shared buffer. Each tile has 18 words. Each word is loaded once globally then read by 7 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. What is the value for "global reads saved vs uncached direct reads"?
A. 306
B. 108
C. 1836
D. 918
~~~

### Question 31

~~~text
An Ascend C kernel partitions a GlobalTensor into 25 disjoint consecutive slices, one per AI Core. Each slice contains 15 tiles of 64 elements, 2 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Select every valid conclusion.
A. Bytes for two input tiles = 128
B. CopyIn calls across all cores = 960
C. Element offset for core 17 = 16320
D. Bytes read per core = 1920
~~~

### Question 32

~~~text
h is a host pointer and d a device pointer to 2-byte elements. Copy 213 elements from h+18 to d+13. Both buffers are large enough. What is the value for "destination byte offset"?
A. 25
B. 36
C. 26
D. 13
~~~

### Question 33

~~~text
Which claims about an automatic array private to a CUDA thread are justified?
A. Its declaration alone does not establish its final physical placement.
B. Some small arrays with constant indices may be scalarized.
C. A private array placed in local memory remains logically thread-private.
D. Dynamic indexing can make scalarization more difficult.
~~~

### Question 34

~~~text
From a 128-byte aligned base, lanes 0 through 24 read one 4-byte global word each at byte offset 28 + 12*lane. Count distinct aligned 32-byte sectors. What is the value for "useful percentage rounded down"?
A. 27
B. 30
C. 31
D. 15
~~~

### Question 35

~~~text
Signal [19, 18, 3, 2, 13], kernel [5, 4, 3]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Report the following metric: output at index 2.
A. 176
B. 31
C. 18
D. 62
~~~

### Question 36

~~~text
A teaching SIMT stack starts with 18 entries. Each of 5 nested splits replaces the top with two paths and one join token. Then 2 entries are popped. Which statements hold?
A. Peak depth = 28
B. New entries pushed before pops, counting all insertions = 15
C. Net increase from start to finish = 8
D. Final depth = 26
~~~

### Question 37

~~~text
CFG entry W, only exit Y. Edges E->T, C->V, E->Z, C->Y, Z->V, V->J, J->C, T->V, W->E. For postdominance consider paths reaching the exit. Which statements hold?
A. Immediate postdominator of J = Z
B. Immediate dominator of J = V
C. Nodes with two outgoing edges = 2
D. Back edges (target dominates source) = 1
~~~

### Question 38

~~~text
A block streams 13 tiles through one shared buffer. Each tile has 12 words. Each word is loaded once globally then read by 6 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Select the correct result for: global reads saved vs uncached direct reads.
A. 780
B. 781
C. 936
D. 1560
~~~

### Question 39

~~~text
14 warps at one PC each have 17 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. What is the value for "warp issues saved per instruction"?
A. 7
B. 6
C. 14
D. 8
~~~

### Question 40

~~~text
Each of 256 threads has its own 26-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Select the correct result for: distinct array elements accessed if every thread reads its own element 0.
A. 256
B. 1
C. 128
D. 26
~~~

### Question 41

~~~text
Compute A[3,3] times B[3,8] with direct dot products. Do not count additions to zero. Find the output elements.
A. 48
B. 72
C. 25
D. 24
~~~

### Question 42

~~~text
A dense float32 matrix has 23 rows and 9 columns. Locate entry (4,3) in zero-based indexing. Which of these claims are true?
A. Row-major element offset = 39
B. Matrix size in bytes = 828
C. Column-major element offset = 39
D. Row-major byte offset = 156
~~~

### Question 43

~~~text
Cover a 650 by 138 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Report the following metric: blocks launched.
A. 350
B. 379
C. 378
D. 756
~~~

### Question 44

~~~text
9 warps at one PC each have 12 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. What is the value for "warp issues saved per instruction"?
A. 5
B. 3
C. 2
D. 1
~~~

### Question 45

~~~text
In a 1-D block of 384 threads, execute if (threadIdx.x % 8 < 1) f(); else g(); Warp width is 32. Report the following metric: threads calling f in the last warp.
A. 28
B. 1
C. 4
D. 2
~~~

### Question 46

~~~text
In a warp ballot result, which bit records the predicate of participating lane 7?
A. Bit 0 regardless of lane
B. Bit 6
C. Bit 7
D. Bit 24
~~~

### Question 47

~~~text
CFG entry U, only exit T. Edges D->Z, M->D, M->T, N->D, U->X, Z->M, X->N, X->P, P->D. For postdominance consider paths reaching the exit. Select every valid conclusion.
A. Nodes with two outgoing edges = 2
B. Immediate postdominator of N = D
C. Immediate dominator of N = X
D. Back edges (target dominates source) = 1
~~~

### Question 48

~~~text
All 32 lanes run 8 instructions. Lanes below 3 then run 26 more, the rest run 10 more. Both paths serialize with no overhead. Select the correct result for: utilization in percent (floor).
A. 50
B. 44
C. 100
D. 88
~~~

### Question 49

~~~text
A dense float32 matrix has 26 rows and 17 columns. Locate entry (21,6) in zero-based indexing. Report the following metric: row-major byte offset.
A. 726
B. 1452
C. 363
D. 708
~~~

### Question 50

~~~text
Cover a 85 by 141 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: blocks launched.
A. 47
B. 396
C. 792
D. 374
~~~
