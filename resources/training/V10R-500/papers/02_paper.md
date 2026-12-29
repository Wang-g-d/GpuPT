# GPU Architecture and Programming · Practice 02

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
h is a host pointer and d a device pointer to 4-byte elements. Copy 744 elements from d+12 to h+16. Both buffers are large enough. What is the value for "source byte offset"?
A. 48
B. 49
C. 96
D. 64
~~~

### Question 2

~~~text
From a 128-byte aligned base, lanes 0 through 27 read one 4-byte global word each at byte offset 88 + 12*lane. Count distinct aligned 32-byte sectors. What is the value for "total sector bytes"?
A. 1408
B. 352
C. 11
D. 112
~~~

### Question 3

~~~text
Signal [4, 17, 5, 14, 13], kernel [5, 4, 3]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. What is the value for "output at index 1"?
A. 141
B. 120
C. 147
D. 36
~~~

### Question 4

~~~text
Compute A[5,12] times B[12,6] with direct dot products. Do not count additions to zero. Select the correct result for: scalar additions.
A. 330
B. 360
C. 30
D. 660
~~~

### Question 5

~~~text
Cover a 559 by 94 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: valid threads in the bottom-right block.
A. 32
B. 18
C. 14
D. 28
~~~

### Question 6

~~~text
In a 1-D block of 96 threads, execute if (threadIdx.x % 4 < 3) f(); else g(); Warp width is 32. Select the correct result for: threads calling g.
A. 24
B. 72
C. 12
D. 23
~~~

### Question 7

~~~text
Cover a 334 by 97 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: valid threads in the bottom-right block.
A. 32
B. 6
C. 5
D. 3
~~~

### Question 8

~~~text
Only lanes 3 through 25 inclusive participate in a 32-lane warp. Predicate P is lane % 8 == 3. Bit j represents lane j. What is the value for "active lanes failing P"?
A. 22
B. 21
C. 20
D. 29
~~~

### Question 9

~~~text
An SM supports 2048 threads, 16 blocks, 65536 registers and 64 KiB shared memory. A block uses 256 threads, 40 registers per thread and 7 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Report the following metric: resident warps.
A. 96
B. 8
C. 64
D. 48
~~~

### Question 10

~~~text
Compute A[5,4] times B[4,2] with direct dot products. Do not count additions to zero. Which of these claims are true?
A. Entries in matrix A = 20
B. Scalar additions = 30
C. Output elements = 10
D. Scalar multiplies = 40
~~~

### Question 11

~~~text
Cover a 617 by 183 image with 16 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Which of these claims are true?
A. Blocks launched = 897
B. Threads in the bottom-right block that skip work = 65
C. Threads launched = 114816
D. Valid threads in the bottom-right block = 63
~~~

### Question 12

~~~text
Lanes 0 to 31 read distinct shared words at 7 + lane*61. Word w maps to bank w % 32. Each bank supplies one word per round. Select the correct result for: service rounds.
A. 1
B. 5
C. 32
D. 2
~~~

### Question 13

~~~text
CFG entry H, only exit A. Edges H->G, G->W, M->L, L->A, B->C, M->G, G->B, L->C, W->C, C->M, B->M. For postdominance consider paths reaching the exit. What is the value for "immediate postdominator of L"?
A. H
B. A
C. G
D. W
~~~

### Question 14

~~~text
For an Ascend C operator that stages a global input tile locally, which statements are valid?
A. GlobalTensor can represent the input region in global memory.
B. Binding a GlobalTensor alone copies the entire input into local storage.
C. LocalTensor can represent the staged tile.
D. The input transfer must finish before its data are consumed.
~~~

### Question 15

~~~text
A dense float32 matrix has 21 rows and 3 columns. Locate entry (13,1) in zero-based indexing. Select every valid conclusion.
A. Matrix size in bytes = 252
B. Column-major element offset = 34
C. Row-major byte offset = 160
D. Row-major element offset = 40
~~~

### Question 16

~~~text
An Ascend C kernel partitions a GlobalTensor into 11 disjoint consecutive slices, one per AI Core. Each slice contains 10 tiles of 32 elements, 2 bytes each. Core IDs start at zero. Each tile uses one CopyIn. Which of these claims are true?
A. CopyIn calls across all cores = 110
B. Bytes read per core = 640
C. Bytes for two input tiles = 64
D. Element offset for core 7 = 256
~~~

### Question 17

~~~text
Which lane-to-address mapping normally minimizes aligned sectors for a full warp reading distinct float32 elements?
A. One separate page per lane
B. Each lane skips 31 elements
C. Consecutive lanes read consecutive aligned elements
D. Successive lanes are a kilobyte apart
~~~

### Question 18

~~~text
3 warps at one PC each have 18 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. What is the value for "unused slots after packing"?
A. 42
B. 10
C. 22
D. 14
~~~

### Question 19

~~~text
A CUDA build reports register spills. Which conclusions are defensible?
A. The number of spill operations always equals the number of excess registers.
B. A spill can increase memory instructions.
C. Spilled values can introduce local-memory traffic.
D. Verbose ptxas output can help quantify spill loads and stores.
~~~

### Question 20

~~~text
From a 128-byte aligned base, lanes 0 through 5 read one 4-byte global word each at byte offset 80 + 28*lane. Count distinct aligned 32-byte sectors. Select every valid conclusion.
A. Useful percentage rounded down = 15
B. Distinct sectors = 5
C. Byte offset of final active lane = 80
D. Total sector bytes = 160
~~~

### Question 21

~~~text
For an interior 22 by 4 output tile (width by height), stage the entire input rectangle with radius 8 on every side. Each float is 4 bytes. Report the following metric: halo elements.
A. 336
B. 672
C. 256
D. 416
~~~

### Question 22

~~~text
For an interior 22 by 19 output tile (width by height), stage the entire input rectangle with radius 2 on every side. Each float is 4 bytes. Report the following metric: halo elements.
A. 16
B. 180
C. 164
D. 90
~~~

### Question 23

~~~text
A CUDA block is dim3(13,15,1). Inspect thread (11,4,0). Count 32-lane warps with x varying fastest, using zero-based indices. Find the lane ID.
A. 11
B. 15
C. 4
D. 31
~~~

### Question 24

~~~text
What is the numerator in theoretical warp occupancy for a fixed launch shape?
A. Completed instructions
B. Maximum resident warps permitted by resource limits
C. Only divergent warps
D. All warps launched across the grid
~~~

### Question 25

~~~text
A CUDA block is dim3(10,10,1). Inspect thread (8,9,0). Count 32-lane warps with x varying fastest, using zero-based indices. Which statements hold?
A. Linear thread rank = 17
B. Warp index = 3
C. Warps allocated to the block = 4
D. Lane ID = 98
~~~

### Question 26

~~~text
Shared memory holds 7 independent arrays of 3 rows and 15 float32 columns. Each row is padded with 5 additional float32 values. Report the following metric: padding bytes in total.
A. 420
B. 840
C. 20
D. 105
~~~

### Question 27

~~~text
Each of 192 threads has its own 9-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Identify the correct statements.
A. Total private array elements allocated = 1728
B. Array bytes per thread = 36
C. Distinct array elements accessed if every thread reads its own element 0 = 192
D. Combined array bytes = 6912
~~~

### Question 28

~~~text
One full warp executes if(lane < 23) { if(lane < 15) A(); else B(); } else C(); After the join, lanes below 8 return; all others call D(). Find the calls to C.
A. 4
B. 17
C. 23
D. 9
~~~

### Question 29

~~~text
Lanes 0 to 25 read distinct shared words at 25 + lane*38. Word w maps to bank w % 32. Each bank supplies one word per round. Select the correct result for: service rounds.
A. 1
B. 16
C. 2
D. 26
~~~

### Question 30

~~~text
Given an image with positive width W and height H and nonnegative zero-based coordinates x and y, which statements hold?
A. Both x below W and y below H are necessary.
B. x equal to W is out of bounds.
C. The last valid column is W-1.
D. y equal to H is out of bounds.
~~~

### Question 31

~~~text
All 32 lanes run 10 instructions. Lanes below 13 then run 5 more, the rest run 17 more. Both paths serialize with no overhead. Find the inactive lane slots.
A. 158
B. 316
C. 284
D. 315
~~~

### Question 32

~~~text
For an interior 8 by 4 output tile (width by height), stage the entire input rectangle with radius 7 on every side. Each float is 4 bytes. Which statements hold?
A. Staged elements = 396
B. Halo elements = 364
C. Staged input width = 22
D. Input bytes = 396
~~~

### Question 33

~~~text
An interior output tile computes a dense square stencil with radius one and no dilation. Which statements hold for a full rectangular input tile?
A. Neighboring output tiles may load overlapping input regions.
B. Corner input cells are needed by corner outputs.
C. Each side needs one extra input row or column.
D. The input rectangle has two more rows than the output tile.
~~~

### Question 34

~~~text
A teaching SIMT stack starts with 4 entries. Each of 14 nested splits replaces the top with two paths and one join token. Then 8 entries are popped. Find the final depth.
A. 10
B. 24
C. 23
D. 12
~~~

### Question 35

~~~text
In a 1-D block of 96 threads, execute if (threadIdx.x % 4 < 3) f(); else g(); Warp width is 32. Find the threads calling g.
A. 12
B. 72
C. 23
D. 24
~~~

### Question 36

~~~text
A CUDA block is dim3(9,6,1). Inspect thread (0,2,0). Count 32-lane warps with x varying fastest, using zero-based indices. Find the lane ID.
A. 22
B. 19
C. 2
D. 18
~~~

### Question 37

~~~text
Which transformation lets a dominator algorithm find postdominators in a single-exit CFG?
A. Delete all branches
B. Reverse the node names only
C. Reverse edges and start at the exit
D. Keep edges and start at entry
~~~

### Question 38

~~~text
A block streams 25 tiles through one shared buffer. Each tile has 11 words. Each word is loaded once globally then read by 9 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. Select the correct result for: global word loads.
A. 225
B. 99
C. 550
D. 275
~~~

### Question 39

~~~text
CFG entry K, only exit H. Edges D->X, D->V, Z->E, E->D, V->J, X->E, K->V, X->H, J->E, V->Z. For postdominance consider paths reaching the exit. Select the correct result for: immediate postdominator of Z.
A. E
B. H
C. V
D. D
~~~

### Question 40

~~~text
Shared memory holds 8 independent arrays of 9 rows and 13 float32 columns. Each row is padded with 4 additional float32 values. Select the correct result for: padding bytes in total.
A. 2304
B. 1152
C. 1153
D. 1184
~~~

### Question 41

~~~text
CFG entry Z, only exit D. Edges H->J, J->F, Z->H, J->V, H->X, V->H, V->W, F->V, W->D, W->F, X->F. For postdominance consider paths reaching the exit. Report the following metric: immediate postdominator of V.
A. W
B. D
C. J
D. X
~~~

### Question 42

~~~text
Cover a 65 by 152 image with 8 by 4 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select every valid conclusion.
A. Threads launched = 10944
B. Valid threads in the bottom-right block = 28
C. Blocks launched = 342
D. Unused threads = 1064
~~~

### Question 43

~~~text
CFG entry P, only exit L. Edges U->N, P->G, K->G, G->X, H->N, G->U, K->H, H->L, N->K, X->N. For postdominance consider paths reaching the exit. Select every valid conclusion.
A. Back edges (target dominates source) = 2
B. Immediate dominator of U = K
C. Nodes with two outgoing edges = 3
D. Immediate postdominator of K = H
~~~

### Question 44

~~~text
4 warps at one PC each have 3 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. What is the value for "unused slots after packing"?
A. 12
B. 20
C. 40
D. 29
~~~

### Question 45

~~~text
With a valid float pointer d on the device, where does d+3 point?
A. Three bytes past d
B. At the address of d itself
C. Three warps past d
D. Three float elements past d
~~~

### Question 46

~~~text
A teaching SIMT stack starts with 12 entries. Each of 15 nested splits replaces the top with two paths and one join token. Then 13 entries are popped. Report the following metric: final depth.
A. 42
B. 29
C. 44
D. 58
~~~

### Question 47

~~~text
In a classic SIMT execution trace, what lowers useful lane-slot utilization when a path runs?
A. Inactive lanes in issued instructions
B. A lower instruction address
C. A change in block index alone
D. An increase in grid size alone
~~~

### Question 48

~~~text
A grid uses 26 identical blocks, each with 164 threads. Each block independently allocates whole warps of 32 lanes. What is the value for "idle slots across the grid"?
A. 28
B. 728
C. 729
D. 1456
~~~

### Question 49

~~~text
A valid 1-D convolution and cross-correlation use the same non-symmetric kernel. What changes in the sliding dot product?
A. Every product changes sign
B. Input length doubles
C. The kernel order is reversed for convolution
D. The stride becomes zero
~~~

### Question 50

~~~text
A grid uses 4 identical blocks, each with 114 threads. Each block independently allocates whole warps of 32 lanes. Find the idle slots across the grid.
A. 72
B. 14
C. 16
D. 56
~~~
