# Practice 07 · Answer key

### 1. B

A, B and C partition lanes into [0,9), [9,20), [20,32). D excludes the first 4. calls to D = 28.

### 2. D

One mask bit represents each lane.

### 3. B

Grid = 23 by 11. Launched = 16192; valid = 14742. Bottom-right block covers 6 by 1. valid threads in the bottom-right block = 6.

### 4. ABCD

Row-major offset = 3*17+10; column-major offset = 10*5+3. Multiply by four for bytes. row-major byte offset = 244; row-major element offset = 61; column-major element offset = 53; matrix size in bytes = 340.

### 5. ABCD

Count unique floor((15+8*lane)/8) values. The 12 sectors contain 384 bytes for 48 useful bytes. byte offset of final active lane = 412; useful percentage rounded down = 12; total sector bytes = 384; distinct sectors = 12.

### 6. C

182 global loads replace 1092 reads. There are 26 load barriers and 25 reuse barriers. global reads saved vs uncached direct reads = 910.

### 7. C

Bank indices repeat every 32/gcd(24,32)=4 lanes. Thus 4 banks serve 32 requests in 8 rounds. last lane bank ID = 13.

### 8. C

Rank = 5*14+3 = 73. Divide by 32 for warp index and take remainder for lane. warps allocated to the block = 6.

### 9. B

168 global loads replace 1848 reads. There are 24 load barriers and 23 reuse barriers. global reads saved vs uncached direct reads = 1680.

### 10. C

Block limits from slots, threads, registers and shared memory are [16, 8, 10, 2]. Minimum 2 gives 512 resident threads. occupancy in percent rounded down = 25.

### 11. CD

18*17=306 threads need ceil(306/32)=10 warps. warps after packing = 10, unused slots after packing = 14, warp issues saved per instruction = 8, active threads after regrouping = 306.

### 12. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of L = V, immediate postdominator of D = E back edges (target dominates source) = 0.

### 13. A

The staged shape is 29 by 25. Subtract 221 interior elements to isolate the halo. input bytes = 2900.

### 14. B

Count unique floor((5+8*lane)/8) values. The 12 sectors contain 384 bytes for 48 useful bytes. useful percentage rounded down = 12.

### 15. C

There are 77 rows at 72 bytes each. Padding alone adds 1232 bytes. row stride in bytes = 72.

### 16. D

Block limits from slots, threads, registers and shared memory are [16, 6, 16, 7]. Minimum 6 gives 1536 resident threads. occupancy in percent rounded down = 100.

### 17. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of Z = F, immediate postdominator of K = T back edges (target dominates source) = 0.

### 18. ABCD

16 outputs each use 4 products and 3 additions. output elements = 16; entries in matrix A = 32; scalar multiplies = 64; scalar additions = 48.

### 19. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of F = Z, immediate postdominator of X = C back edges (target dominates source) = 0.

### 20. ABD

Useful slots = 32*3+19*9+13*3 = 306; issued instructions = 15. useful lane-instructions = 306; utilization in percent (floor) = 63; warp instructions issued = 15; inactive lane slots = 174.

### 21. A

Grid = 50 by 22. Launched = 140800; valid = 136912. Bottom-right block covers 12 by 4. valid threads in the bottom-right block = 48.

### 22. C

True lanes are [11, 19]; combine their bit weights. The active count is 18. lanes taking P = 2.

### 23. ABCD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of F = W, immediate postdominator of M = K back edges (target dominates source) = 0; immediate postdominator of M = K; immediate dominator of F = W; nodes with two outgoing edges = 1.

### 24. ABCD

The array is private to one thread. Each copy occupies 96 bytes, so 320 copies occupy 30720 bytes. distinct array elements accessed if every thread reads its own element 0 = 320; total private array elements allocated = 7680; combined array bytes = 30720; array bytes per thread = 96.

### 25. AB

12*18=216 threads need ceil(216/32)=7 warps. warps after packing = 7; active threads after regrouping = 216; warp issues saved per instruction = 5; unused slots after packing = 8.

### 26. B

Slide the three weights across successive windows. Weighted sums are [50, 35, 26]. output at index 0 = 50.

### 27. D

9*6=54 threads need ceil(54/32)=2 warps. warp issues saved per instruction = 7.

### 28. A

The count argument uses bytes.

### 29. D

Each period of 6 selects 4 lanes for f. Counts by warp are [22, 22, 20, 22, 22, 20, 22, 22, 20, 22, 22, 20]. threads calling f = 256.

### 30. D

Count unique floor((24+4*lane)/8) values. The 13 sectors contain 416 bytes for 104 useful bytes. useful percentage rounded down = 25.

### 31. A

True lanes are [15, 25]; combine their bit weights. The active count is 22. lanes taking P = 2.

### 32. C

EnQue publishes the tensor on the queue.

### 33. A

Private scope does not imply register residency.

### 34. ABCD

Grid = 22 by 23. Launched = 129536; valid = 121541. Bottom-right block covers 7 by 3. unused threads = 7995; threads launched = 129536; blocks launched = 506; valid threads in the bottom-right block = 21.

### 35. B

Rank = 1*19+14 = 33. Divide by 32 for warp index and take remainder for lane. warps allocated to the block = 3.

### 36. ACD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of J = Y, immediate postdominator of H = V immediate dominator of J = Y, immediate postdominator of H = V, back edges (target dominates source) = 0, nodes with two outgoing edges = 1.

### 37. B

Bank indices repeat every 32/gcd(30,32)=16 lanes. Thus 16 banks serve 29 requests in 2 rounds. last lane bank ID = 1.

### 38. A

Each slice has 2304 elements. Multiply by core ID for the starting index, or by 4 for slice bytes. bytes read per core = 9216.

### 39. CD

Useful slots = 32*9+21*12+11*12 = 672; issued instructions = 33. utilization in percent (floor) = 63; warp instructions issued = 33; useful lane-instructions = 672; inactive lane slots = 384.

### 40. C

The staged shape is 32 by 20. Subtract 364 interior elements to isolate the halo. input bytes = 2560.

### 41. A

Net growth per split is 3-1=2. Peak = 57; final depth = 41. net increase from start to finish = 22.

### 42. ABC

There are 216 rows at 88 bytes each. Padding alone adds 3456 bytes. bytes for all arrays = 19008, padding bytes in total = 3456, row stride in bytes = 88, unpadded bytes across all arrays = 15552.

### 43. D

Pointer offsets are in elements. Multiply offsets and count by 2 to obtain bytes. Source is d. destination byte offset = 18.

### 44. D

92 outputs each use 13 products and 12 additions. output elements = 92.

### 45. B

Grid = 5 by 5. Launched = 6400; valid = 5365. Bottom-right block covers 17 by 5. valid threads in the bottom-right block = 85.

### 46. D

Each block allocates 6 warps with 21 idle slots in its last warp. Blocks cannot share warps. allocated warps across the grid = 120.

### 47. ABC

Rank = 13*18+1 = 235. Divide by 32 for warp index and take remainder for lane. linear thread rank = 235, lane ID = 11, warps allocated to the block = 9, warp index = 7.

### 48. BC

Grid = 24 by 7. Launched = 43008; valid = 39379. Bottom-right block covers 7 by 5. unused threads = 3629, valid threads in the bottom-right block = 35, blocks launched = 168, threads launched = 43008, threads in the bottom-right block that skip work = 221.

### 49. C

Slide the three weights across successive windows. Weighted sums are [95, 73, 120]. output at index 0 = 95.

### 50. D

There are 96 rows at 76 bytes each. Padding alone adds 1536 bytes. row stride in bytes = 76.
