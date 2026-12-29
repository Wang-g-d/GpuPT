# GPU Architecture and Programming · Practice 01

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
A partial CUDA block cooperatively fills a shared tile with zero padding before a stencil. Which practices are valid?
A. Guard global reads with the image bounds.
B. Guard output writes separately from tile loading.
C. Fill missing tile entries with zero.
D. Have all block threads reach the load barrier.
~~~

### Question 2

~~~text
From a 128-byte aligned base, lanes 0 through 6 read one 4-byte global word each at byte offset 76 + 12*lane. Count distinct aligned 32-byte sectors. Select the correct result for: distinct sectors.
A. 7
B. 6
C. 1
D. 3
~~~

### Question 3

~~~text
All 32 lanes run 3 instructions. Lanes below 19 then run 17 more, the rest run 17 more. Both paths serialize with no overhead. Identify the correct statements.
A. Utilization in percent (floor) = 54
B. Useful lane-instructions = 640
C. Warp instructions issued = 34
D. Inactive lane slots = 640
~~~

### Question 4

~~~text
A host thread launches a kernel asynchronously in stream s. Which statements about checking errors are correct?
A. A successful immediate launch check does not guarantee the kernel completed.
B. A later synchronization may report an execution failure.
C. cudaPeekAtLastError clears the last error state.
D. An immediate launch check synchronizes every stream.
~~~

### Question 5

~~~text
Only lanes 6 through 24 inclusive participate in a 32-lane warp. Predicate P is lane % 8 == 3. Bit j represents lane j. Report the following metric: true-path mask as an unsigned integer.
A. 263168
B. 526336
C. 1052672
D. 2
~~~

### Question 6

~~~text
An Ascend C operator streams tiles through a double-buffered input queue. Which design considerations apply?
A. A slot must not be overwritten while its previous data are still needed.
B. One tile may be transferred while a different tile is computed.
C. Speedup depends on available overlap and hardware resources.
D. Two live buffers require room for both payloads.
~~~

### Question 7

~~~text
Cover a 645 by 46 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the unused threads.
A. 5172
B. 2586
C. 226
D. 1293
~~~

### Question 8

~~~text
Signal [11, 7, 16, 10, 6], kernel [4, 7, 5]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Find the output at index 0.
A. 190
B. 174
C. 173
D. 346
~~~

### Question 9

~~~text
For an interior 25 by 11 output tile (width by height), stage the entire input rectangle with radius 4 on every side. Each float is 4 bytes. Find the staged elements.
A. 435
B. 627
C. 275
D. 2508
~~~

### Question 10

~~~text
h is a host pointer and d a device pointer to 4-byte elements. Copy 549 elements from d+10 to h+6. Both buffers are large enough. Select every valid conclusion.
A. Source byte offset = 40
B. Elements in the interval being copied = 549
C. CudaMemcpy byte count = 2196
D. Destination byte offset = 24
~~~

### Question 11

~~~text
CFG entry N, only exit M. Edges N->T, W->U, U->B, Z->U, W->B, B->D, T->W, D->M, T->Z. For postdominance consider paths reaching the exit. What is the value for "immediate dominator of U"?
A. N
B. Z
C. B
D. T
~~~

### Question 12

~~~text
Cover a 792 by 99 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. What is the value for "unused threads"?
A. 792
B. 1584
C. 793
D. 8
~~~

### Question 13

~~~text
In a classic SIMT model, a warp issues a register move predicated on a per-lane condition. Which statements hold?
A. An enabled lane may update its own destination.
B. The predicate may differ between lanes.
C. An inactive lane provides no useful move result.
D. A false predicate suppresses the destination update for that lane.
~~~

### Question 14

~~~text
Only lanes 9 through 29 inclusive participate in a 32-lane warp. Predicate P is lane % 4 == 2. Bit j represents lane j. Report the following metric: true-path mask as an unsigned integer.
A. 5
B. 143165440
C. 71582720
D. 35791360
~~~

### Question 15

~~~text
Lanes 0 to 31 read distinct shared words at 16 + lane*53. Word w maps to bank w % 32. Each bank supplies one word per round. Select the correct result for: banks used.
A. 16
B. 32
C. 31
D. 1
~~~

### Question 16

~~~text
A teaching SIMT stack starts with 15 entries. Each of 16 nested splits replaces the top with two paths and one join token. Then 2 entries are popped. Select the correct result for: peak depth.
A. 31
B. 23
C. 46
D. 47
~~~

### Question 17

~~~text
A grid uses 17 identical blocks, each with 613 threads. Each block independently allocates whole warps of 32 lanes. Select the correct result for: allocated warps across the grid.
A. 326
B. 20
C. 340
D. 323
~~~

### Question 18

~~~text
Lanes 0 to 20 read distinct shared words at 18 + lane*38. Word w maps to bank w % 32. Each bank supplies one word per round. Which statements hold?
A. Service rounds = 2
B. Last lane bank ID = 10
C. Unused banks = 32
D. Banks used = 16
~~~

### Question 19

~~~text
18 warps at one PC each have 7 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Select every valid conclusion.
A. Warps after packing = 4
B. Unused slots after packing = 2
C. Warp issues saved per instruction = 14
D. Active threads after regrouping = 126
~~~

### Question 20

~~~text
Cover a 98 by 69 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Find the unused threads.
A. 4908
B. 9216
C. 2454
D. 6762
~~~

### Question 21

~~~text
CFG entry P, only exit G. Edges P->U, Y->B, M->Y, B->G, C->M, C->Y, U->N, U->C, N->M. For postdominance consider paths reaching the exit. Find the immediate dominator of Y.
A. G
B. U
C. C
D. B
~~~

### Question 22

~~~text
For a dense row-major matrix without padding, which increment moves down one row in the same column?
A. One element for every shape
B. One byte for every shape
C. Number of columns in elements
D. Number of rows in elements
~~~

### Question 23

~~~text
A full warp loads the same set of distinct aligned float32 words before and after a permutation of the lane mapping. Each load is one warp instruction. Which quantities are invariant?
A. The word delivered to lane zero for every permutation.
B. The set of byte addresses read.
C. The number of distinct 32-byte sectors touched.
D. The number of useful bytes requested.
~~~

### Question 24

~~~text
For an interior 6 by 19 output tile (width by height), stage the entire input rectangle with radius 6 on every side. Each float is 4 bytes. What is the value for "staged elements"?
A. 1116
B. 114
C. 2232
D. 558
~~~

### Question 25

~~~text
A CUDA block is dim3(20,10,1). Inspect thread (1,7,0). Count 32-lane warps with x varying fastest, using zero-based indices. What is the value for "linear thread rank"?
A. 142
B. 173
C. 141
D. 282
~~~

### Question 26

~~~text
Lanes 0 to 22 read distinct shared words at 15 + lane*16. Word w maps to bank w % 32. Each bank supplies one word per round. Find the banks used.
A. 23
B. 16
C. 2
D. 1
~~~

### Question 27

~~~text
Compute A[26,4] times B[4,8] with direct dot products. Do not count additions to zero. Identify the correct statements.
A. Output elements = 832
B. Entries in matrix A = 208
C. Scalar additions = 624
D. Scalar multiplies = 832
~~~

### Question 28

~~~text
Only shared memory per block doubles on an SM of fixed capacity. Assume exact allocation and fixed remaining resource limits. Which statements follow?
A. Another resource can remain the bottleneck.
B. The new shared-memory bound is the floor of capacity divided by the new per-block request.
C. The resource-limited resident block count cannot increase.
D. The shared-memory block bound cannot increase.
~~~

### Question 29

~~~text
CFG entry B, only exit W. Edges N->K, Y->W, A->N, X->N, H->A, K->Y, H->X, B->H. For postdominance consider paths reaching the exit. Report the following metric: immediate dominator of X.
A. H
B. B
C. W
D. A
~~~

### Question 30

~~~text
From a 128-byte aligned base, lanes 0 through 13 read one 4-byte global word each at byte offset 104 + 24*lane. Count distinct aligned 32-byte sectors. What is the value for "distinct sectors"?
A. 6
B. 14
C. 11
D. 2
~~~

### Question 31

~~~text
Lanes 0 to 31 read distinct shared words at 11 + lane*63. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "banks used"?
A. 1
B. 32
C. 16
D. 31
~~~

### Question 32

~~~text
CFG entry W, only exit F. Edges V->Z, Z->F, P->N, G->P, W->G, L->N, N->V, G->L. For postdominance consider paths reaching the exit. Which statements hold?
A. Nodes with two outgoing edges = 1
B. Back edges (target dominates source) = 8
C. Immediate dominator of L = Z
D. Immediate postdominator of N = V
~~~

### Question 33

~~~text
A local-memory access hits a device cache. Does that change the logical scope of the variable?
A. Yes, it becomes a grid variable
B. Yes, it becomes a host global
C. Yes, it becomes block-shared
D. No, the object is still thread-private
~~~

### Question 34

~~~text
One full warp executes if(lane < 29) { if(lane < 11) A(); else B(); } else C(); After the join, lanes below 3 return; all others call D(). Report the following metric: calls to B.
A. 19
B. 21
C. 29
D. 18
~~~

### Question 35

~~~text
An SM supports 2048 threads, 16 blocks, 65536 registers and 128 KiB shared memory. A block uses 192 threads, 32 registers per thread and 10 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Report the following metric: resident blocks.
A. 10
B. 12
C. 20
D. 16
~~~

### Question 36

~~~text
Each of 96 threads has its own 15-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. What is the value for "combined array bytes"?
A. 60
B. 1440
C. 5760
D. 11520
~~~

### Question 37

~~~text
In a reachable CFG, v dominates u and there is an edge from u to v, with u and v distinct. Which statements follow?
A. The edge meets the dominance test for a back edge.
B. A directed cycle contains both u and v.
C. Every path from entry to u passes through v.
D. Removing v makes u unreachable from the original entry, assuming v is not the entry.
~~~

### Question 38

~~~text
Shared memory holds 6 independent arrays of 18 rows and 12 float32 columns. Each row is padded with 5 additional float32 values. What is the value for "bytes for all arrays"?
A. 7376
B. 7345
C. 7344
D. 14688
~~~

### Question 39

~~~text
For a 1-D grid-stride loop with one initial index per thread, what stride covers the next complete grid span?
A. gridDim.x + blockDim.x
B. gridDim.x * blockDim.x
C. blockIdx.x * blockDim.x
D. threadIdx.x + 1
~~~

### Question 40

~~~text
A teaching SIMT stack starts with 18 entries. Each of 13 nested splits replaces the top with two paths and one join token. Then 11 entries are popped. Find the peak depth.
A. 57
B. 88
C. 44
D. 31
~~~

### Question 41

~~~text
Compute A[6,6] times B[6,5] with direct dot products. Do not count additions to zero. Find the scalar multiplies.
A. 180
B. 36
C. 30
D. 150
~~~

### Question 42

~~~text
In a 1-D block of 384 threads, execute if (threadIdx.x % 6 < 3) f(); else g(); Warp width is 32. Report the following metric: threads calling f.
A. 64
B. 96
C. 192
D. 384
~~~

### Question 43

~~~text
In a 1-D block of 128 threads, execute if (threadIdx.x % 4 < 3) f(); else g(); Warp width is 32. Select the correct result for: threads calling f.
A. 48
B. 96
C. 32
D. 384
~~~

### Question 44

~~~text
A dense float32 matrix has 4 rows and 14 columns. Locate entry (2,2) in zero-based indexing. Find the row-major element offset.
A. 10
B. 29
C. 30
D. 15
~~~

### Question 45

~~~text
All 32 lanes run 5 instructions. Lanes below 5 then run 10 more, the rest run 8 more. Both paths serialize with no overhead. Report the following metric: useful lane-instructions.
A. 426
B. 736
C. 266
D. 852
~~~

### Question 46

~~~text
Cover a 283 by 126 image with 16 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select every valid conclusion.
A. Blocks launched = 288
B. Threads in the bottom-right block that skip work = 62
C. Unused threads = 62
D. Valid threads in the bottom-right block = 66
~~~

### Question 47

~~~text
A block streams 16 tiles through one shared buffer. Each tile has 6 words. Each word is loaded once globally then read by 2 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Find the barrier phases.
A. 62
B. 32
C. 63
D. 31
~~~

### Question 48

~~~text
An Ascend C kernel partitions a GlobalTensor into 17 disjoint consecutive slices, one per AI Core. Each slice contains 11 tiles of 64 elements, 4 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Find the element offset for core 13.
A. 896
B. 9152
C. 18304
D. 36608
~~~

### Question 49

~~~text
A CUDA block is dim3(17,17,1). Inspect thread (5,6,0). Count 32-lane warps with x varying fastest, using zero-based indices. Select the correct result for: linear thread rank.
A. 107
B. 108
C. 139
D. 214
~~~

### Question 50

~~~text
18 warps at one PC each have 21 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Select the correct result for: warps after packing.
A. 12
B. 6
C. 11
D. 8
~~~
