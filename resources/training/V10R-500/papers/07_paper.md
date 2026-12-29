# GPU Architecture and Programming · Practice 07

36 single-answer and 14 multiple-answer questions. Each is worth 2 points. Select every correct option.

### Question 1

~~~text
One full warp executes if(lane < 20) { if(lane < 9) A(); else B(); } else C(); After the join, lanes below 4 return; all others call D(). Report the following metric: calls to D.
A. 30
B. 28
C. 32
D. 29
~~~

### Question 2

~~~text
In the classic SIMT stack model, which field identifies the lanes that participate in a pending path?
A. Stack depth
B. Grid dimension
C. Join PC alone
D. Active mask
~~~

### Question 3

~~~text
Cover a 182 by 81 image with 8 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: valid threads in the bottom-right block.
A. 12
B. 6
C. 3
D. 7
~~~

### Question 4

~~~text
A dense float32 matrix has 5 rows and 17 columns. Locate entry (3,10) in zero-based indexing. Which statements hold?
A. Matrix size in bytes = 340
B. Column-major element offset = 53
C. Row-major byte offset = 244
D. Row-major element offset = 61
~~~

### Question 5

~~~text
From a 128-byte aligned base, lanes 0 through 11 read one 4-byte global word each at byte offset 60 + 32*lane. Count distinct aligned 32-byte sectors. Identify the correct statements.
A. Total sector bytes = 384
B. Byte offset of final active lane = 412
C. Useful percentage rounded down = 12
D. Distinct sectors = 12
~~~

### Question 6

~~~text
A block streams 26 tiles through one shared buffer. Each tile has 7 words. Each word is loaded once globally then read by 6 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. What is the value for "global reads saved vs uncached direct reads"?
A. 455
B. 182
C. 910
D. 35
~~~

### Question 7

~~~text
Lanes 0 to 31 read distinct shared words at 5 + lane*24. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "last lane bank ID"?
A. 5
B. 6
C. 13
D. 24
~~~

### Question 8

~~~text
A CUDA block is dim3(14,13,1). Inspect thread (3,5,0). Count 32-lane warps with x varying fastest, using zero-based indices. Find the warps allocated to the block.
A. 13
B. 12
C. 6
D. 14
~~~

### Question 9

~~~text
A block streams 24 tiles through one shared buffer. Each tile has 7 words. Each word is loaded once globally then read by 11 consumers. A block barrier follows each load phase and precedes each overwrite. No final overwrite occurs. What is the value for "global reads saved vs uncached direct reads"?
A. 840
B. 1680
C. 70
D. 168
~~~

### Question 10

~~~text
An SM supports 2048 threads, 16 blocks, 65536 registers and 64 KiB shared memory. A block uses 256 threads, 24 registers per thread and 23 KiB shared memory. Warp width 32. Ignore rounding and all other limits. What is the value for "occupancy in percent rounded down"?
A. 50
B. 100
C. 25
D. 26
~~~

### Question 11

~~~text
18 warps at one PC each have 17 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Which of these claims are true?
A. Warps after packing = 9
B. Active threads after regrouping = 35
C. Warp issues saved per instruction = 8
D. Unused slots after packing = 14
~~~

### Question 12

~~~text
CFG entry J, only exit E. Edges J->A, V->L, D->E, A->H, L->D, B->V, A->B, H->V. For postdominance consider paths reaching the exit. Select the correct result for: back edges (target dominates source).
A. 3
B. 1
C. 8
D. 0
~~~

### Question 13

~~~text
For an interior 17 by 13 output tile (width by height), stage the entire input rectangle with radius 6 on every side. Each float is 4 bytes. What is the value for "input bytes"?
A. 2900
B. 725
C. 5800
D. 884
~~~

### Question 14

~~~text
From a 128-byte aligned base, lanes 0 through 11 read one 4-byte global word each at byte offset 20 + 32*lane. Count distinct aligned 32-byte sectors. Find the useful percentage rounded down.
A. 6
B. 12
C. 100
D. 11
~~~

### Question 15

~~~text
Shared memory holds 7 independent arrays of 11 rows and 14 float32 columns. Each row is padded with 4 additional float32 values. What is the value for "row stride in bytes"?
A. 73
B. 18
C. 72
D. 144
~~~

### Question 16

~~~text
An SM supports 1536 threads, 16 blocks, 65536 registers and 96 KiB shared memory. A block uses 256 threads, 16 registers per thread and 13 KiB shared memory. Warp width 32. Ignore rounding and all other limits. Report the following metric: occupancy in percent rounded down.
A. 50
B. 16
C. 37
D. 100
~~~

### Question 17

~~~text
CFG entry J, only exit R. Edges Z->K, K->T, Z->T, J->F, G->R, T->G, F->Z, F->M, M->K. For postdominance consider paths reaching the exit. Report the following metric: back edges (target dominates source).
A. 8
B. 9
C. 3
D. 0
~~~

### Question 18

~~~text
Compute A[8,4] times B[4,2] with direct dot products. Do not count additions to zero. Which statements hold?
A. Scalar multiplies = 64
B. Output elements = 16
C. Scalar additions = 48
D. Entries in matrix A = 32
~~~

### Question 19

~~~text
CFG entry J, only exit B. Edges Z->F, J->Z, C->B, Y->X, F->X, Z->N, X->C, N->Y, F->Y. For postdominance consider paths reaching the exit. Find the back edges (target dominates source).
A. 0
B. 3
C. 9
D. 8
~~~

### Question 20

~~~text
All 32 lanes run 3 instructions. Lanes below 19 then run 9 more, the rest run 3 more. Both paths serialize with no overhead. Which of these claims are true?
A. Utilization in percent (floor) = 63
B. Useful lane-instructions = 306
C. Inactive lane slots = 480
D. Warp instructions issued = 15
~~~

### Question 21

~~~text
Cover a 796 by 172 image with 16 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: valid threads in the bottom-right block.
A. 48
B. 24
C. 80
D. 128
~~~

### Question 22

~~~text
Only lanes 6 through 23 inclusive participate in a 32-lane warp. Predicate P is lane % 8 == 3. Bit j represents lane j. Report the following metric: lanes taking P.
A. 18
B. 0
C. 2
D. 1
~~~

### Question 23

~~~text
CFG entry W, only exit T. Edges K->T, B->J, M->K, W->F, J->M, F->B, H->J, F->H. For postdominance consider paths reaching the exit. Select every valid conclusion.
A. Nodes with two outgoing edges = 1
B. Immediate dominator of F = W
C. Back edges (target dominates source) = 0
D. Immediate postdominator of M = K
~~~

### Question 24

~~~text
Each of 320 threads has its own 24-element float32 array. Indexing is dynamic and the compiler places each entire array in CUDA local memory. Ignore padding. Select every valid conclusion.
A. Distinct array elements accessed if every thread reads its own element 0 = 320
B. Total private array elements allocated = 7680
C. Array bytes per thread = 96
D. Combined array bytes = 30720
~~~

### Question 25

~~~text
12 warps at one PC each have 18 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. Which of these claims are true?
A. Warps after packing = 7
B. Active threads after regrouping = 216
C. Warp issues saved per instruction = 6
D. Unused slots after packing = 168
~~~

### Question 26

~~~text
Signal [6, 12, 2, 5, 7], kernel [2, 3, 1]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. What is the value for "output at index 0"?
A. 35
B. 50
C. 100
D. 51
~~~

### Question 27

~~~text
9 warps at one PC each have 6 active lanes. Ideal dynamic warp formation freely regroups these threads into the fewest 32-lane warps. What is the value for "warp issues saved per instruction"?
A. 3
B. 1
C. 2
D. 7
~~~

### Question 28

~~~text
What does the third argument of cudaMemcpy specify?
A. Bytes to copy
B. Destination pitch only
C. Elements regardless of type
D. Number of warps
~~~

### Question 29

~~~text
In a 1-D block of 384 threads, execute if (threadIdx.x % 6 < 4) f(); else g(); Warp width is 32. Find the threads calling f.
A. 64
B. 512
C. 128
D. 256
~~~

### Question 30

~~~text
From a 128-byte aligned base, lanes 0 through 25 read one 4-byte global word each at byte offset 96 + 16*lane. Count distinct aligned 32-byte sectors. What is the value for "useful percentage rounded down"?
A. 81
B. 50
C. 100
D. 25
~~~

### Question 31

~~~text
Only lanes 7 through 28 inclusive participate in a 32-lane warp. Predicate P is lane % 10 == 5. Bit j represents lane j. Select the correct result for: lanes taking P.
A. 2
B. 22
C. 1
D. 3
~~~

### Question 32

~~~text
Which Ascend C queue operation makes an allocated and filled tensor available to a consumer?
A. InitBuffer
B. FreeTensor
C. EnQue
D. AllocTensor
~~~

### Question 33

~~~text
Where is CUDA local memory physically backed on discrete NVIDIA GPUs?
A. Device memory, subject to caching
B. Only the register file
C. Host executable text
D. Only the shared memory array
~~~

### Question 34

~~~text
Cover a 679 by 179 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Identify the correct statements.
A. Valid threads in the bottom-right block = 21
B. Threads launched = 129536
C. Unused threads = 7995
D. Blocks launched = 506
~~~

### Question 35

~~~text
A CUDA block is dim3(19,4,1). Inspect thread (14,1,0). Count 32-lane warps with x varying fastest, using zero-based indices. Report the following metric: warps allocated to the block.
A. 19
B. 3
C. 4
D. 6
~~~

### Question 36

~~~text
CFG entry Y, only exit U. Edges D->X, Y->J, X->U, J->R, H->V, V->D, R->V, J->H. For postdominance consider paths reaching the exit. Which statements hold?
A. Back edges (target dominates source) = 0
B. Immediate postdominator of H = J
C. Immediate dominator of J = Y
D. Nodes with two outgoing edges = 1
~~~

### Question 37

~~~text
Lanes 0 to 28 read distinct shared words at 25 + lane*30. Word w maps to bank w % 32. Each bank supplies one word per round. What is the value for "last lane bank ID"?
A. 0
B. 1
C. 31
D. 25
~~~

### Question 38

~~~text
An Ascend C kernel partitions a GlobalTensor into 18 disjoint consecutive slices, one per AI Core. Each slice contains 18 tiles of 128 elements, 4 bytes each. Core IDs start at zero. Each tile uses one CopyIn. What is the value for "bytes read per core"?
A. 9216
B. 4608
C. 2304
D. 512
~~~

### Question 39

~~~text
All 32 lanes run 9 instructions. Lanes below 21 then run 12 more, the rest run 12 more. Both paths serialize with no overhead. Which of these claims are true?
A. Inactive lane slots = 768
B. Useful lane-instructions = 384
C. Warp instructions issued = 33
D. Utilization in percent (floor) = 63
~~~

### Question 40

~~~text
For an interior 26 by 14 output tile (width by height), stage the entire input rectangle with radius 3 on every side. Each float is 4 bytes. Select the correct result for: input bytes.
A. 1456
B. 640
C. 2560
D. 5120
~~~

### Question 41

~~~text
A teaching SIMT stack starts with 19 entries. Each of 19 nested splits replaces the top with two paths and one join token. Then 16 entries are popped. What is the value for "net increase from start to finish"?
A. 22
B. 11
C. 3
D. 21
~~~

### Question 42

~~~text
Shared memory holds 9 independent arrays of 24 rows and 18 float32 columns. Each row is padded with 4 additional float32 values. Identify the correct statements.
A. Row stride in bytes = 88
B. Padding bytes in total = 3456
C. Unpadded bytes across all arrays = 15552
D. Bytes for all arrays = 2112
~~~

### Question 43

~~~text
h is a host pointer and d a device pointer to 2-byte elements. Copy 755 elements from d+13 to h+9. Both buffers are large enough. Select the correct result for: destination byte offset.
A. 9
B. 26
C. 17
D. 18
~~~

### Question 44

~~~text
Compute A[23,13] times B[13,4] with direct dot products. Do not count additions to zero. Find the output elements.
A. 299
B. 93
C. 184
D. 92
~~~

### Question 45

~~~text
Cover a 145 by 37 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Select the correct result for: valid threads in the bottom-right block.
A. 84
B. 85
C. 256
D. 42
~~~

### Question 46

~~~text
A grid uses 20 identical blocks, each with 171 threads. Each block independently allocates whole warps of 32 lanes. Select the correct result for: allocated warps across the grid.
A. 100
B. 107
C. 6
D. 120
~~~

### Question 47

~~~text
A CUDA block is dim3(18,15,1). Inspect thread (1,13,0). Count 32-lane warps with x varying fastest, using zero-based indices. Which statements hold?
A. Warp index = 7
B. Lane ID = 11
C. Warps allocated to the block = 9
D. Linear thread rank = 28
~~~

### Question 48

~~~text
Cover a 743 by 53 image with 32 by 8 CUDA blocks and the smallest rectangular grid. One thread per pixel, skipping out-of-range coordinates. Which of these claims are true?
A. Unused threads = 221
B. Valid threads in the bottom-right block = 35
C. Threads launched = 43008
D. Threads in the bottom-right block that skip work = 35
~~~

### Question 49

~~~text
Signal [11, 3, 2, 8, 15], kernel [7, 2, 6]. Use valid unit-stride cross-correlation without reversing the kernel. Index from zero. Select the correct result for: output at index 0.
A. 73
B. 16
C. 95
D. 86
~~~

### Question 50

~~~text
Shared memory holds 4 independent arrays of 24 rows and 15 float32 columns. Each row is padded with 4 additional float32 values. Select the correct result for: row stride in bytes.
A. 16
B. 19
C. 60
D. 76
~~~
