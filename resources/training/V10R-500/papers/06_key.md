# Practice 06 · Answer key

### 1. C

True lanes are [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25]; combine their bit weights. The active count is 24. active lanes failing P = 12.

### 2. AC

The staged shape is 27 by 20. Subtract 78 interior elements to isolate the halo. staged elements = 540, halo elements = 462, input bytes = 2160, staged input width = 27.

### 3. CD

Grid = 39 by 13. Launched = 64896; valid = 59073. Bottom-right block covers 1 by 1. unused threads = 5823, valid threads in the bottom-right block = 1, blocks launched = 507, threads launched = 64896, threads in the bottom-right block that skip work = 127.

### 4. ABD

Rank = 10*11+0 = 110. Divide by 32 for warp index and take remainder for lane. lane ID = 14; warp index = 3; linear thread rank = 110; warps allocated to the block = 5.

### 5. C

Row-major offset = 20*3+2; column-major offset = 2*23+20. Multiply by four for bytes. column-major element offset = 66.

### 6. ABCD

A, B and C partition lanes into [0,11), [11,18), [18,32). D excludes the first 7. calls to D = 25; calls to B = 7; calls to C = 14; calls to A = 11.

### 7. C

The staged shape is 23 by 24. Subtract 56 interior elements to isolate the halo. halo elements = 496.

### 8. C

Each block allocates 7 warps with 2 idle slots in its last warp. Blocks cannot share warps. fully populated warps across the grid = 42.

### 9. B

13*26=338 threads need ceil(338/32)=11 warps. unused slots after packing = 14.

### 10. D

Grid = 26 by 13. Launched = 173056; valid = 160949. Bottom-right block covers 17 by 5. unused threads = 12107.

### 11. C

Grid = 16 by 4. Launched = 16384; valid = 14384. Bottom-right block covers 16 by 5. unused threads = 2000.

### 12. ABCD

Useful slots = 32*4+4*25+28*18 = 732; issued instructions = 47. warp instructions issued = 47; inactive lane slots = 772; utilization in percent (floor) = 48; useful lane-instructions = 732.

### 13. D

Each block allocates 5 warps with 1 idle slots in its last warp. Blocks cannot share warps. fully populated warps across the grid = 92.

### 14. A

Grid = 81 by 33. Launched = 85536; valid = 84876. Bottom-right block covers 3 by 4. unused threads = 660.

### 15. C

A, B and C partition lanes into [0,15), [15,27), [27,32). D excludes the first 4. calls to C = 5.

### 16. BCD

Block limits from slots, threads, registers and shared memory are [16, 8, 6, 3]. Minimum 3 gives 576 resident threads. resident blocks = 3, resident warps = 18, occupancy in percent rounded down = 37, registers allocated per block = 10752.

### 17. D

Rank = 9*17+1 = 154. Divide by 32 for warp index and take remainder for lane. lane ID = 26.

### 18. D

190 outputs each use 10 products and 9 additions. scalar additions = 1710.

### 19. C

The array is private to one thread. Each copy occupies 16 bytes, so 64 copies occupy 1024 bytes. array bytes per thread = 16.

### 20. C

Each slice has 576 elements. Multiply by core ID for the starting index, or by 4 for slice bytes. CopyIn calls across all cores = 117.

### 21. D

Synchronizing the stream waits for its preceding work.

### 22. C

Slide the three weights across successive windows. Weighted sums are [88, 83, 137]. output at index 2 = 137.

### 23. B

100 global loads replace 600 reads. There are 10 load barriers and 9 reuse barriers. global word loads = 100.

### 24. B

Grid = 30 by 23. Launched = 176640; valid = 172040. Bottom-right block covers 7 by 8. unused threads = 4600.

### 25. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['E->C']. immediate dominator of Y = C, immediate postdominator of C = E immediate postdominator of C = E.

### 26. A

Block limits from slots, threads, registers and shared memory are [16, 9, 8, 2]. Minimum 2 gives 320 resident threads. resident warps = 10.

### 27. ABCD

Graph management, operator implementation, and physical execution are distinct layers.

### 28. ABCD

Useful slots = 32*4+20*7+12*4 = 316; issued instructions = 15. useful lane-instructions = 316; utilization in percent (floor) = 65; inactive lane slots = 164; warp instructions issued = 15.

### 29. AC

Bank indices repeat every 32/gcd(58,32)=16 lanes. Thus 16 banks serve 32 requests in 2 rounds. unused banks = 16; service rounds = 2; last lane bank ID = 10; banks used = 16.

### 30. D

Bank indices repeat every 32/gcd(34,32)=16 lanes. Thus 16 banks serve 32 requests in 2 rounds. service rounds = 2.

### 31. AC

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['H->L', 'U->Y']. immediate dominator of T = L, immediate postdominator of L = Y immediate dominator of T = L, immediate postdominator of L = Y, back edges (target dominates source) = 2, nodes with two outgoing edges = 3.

### 32. B

There are 16 rows at 44 bytes each. Padding alone adds 256 bytes. padding bytes in total = 256.

### 33. C

Masked execution commits updates only for participating lanes.

### 34. D

Count unique floor((6+5*lane)/8) values. The 5 sectors contain 160 bytes for 28 useful bytes. total sector bytes = 160.

### 35. D

Dynamic indexing can make register selection impractical.

### 36. D

Slide the three weights across successive windows. Weighted sums are [239, 274, 207]. output at index 2 = 207.

### 37. AB

True lanes are [5, 9, 13, 17, 21]; combine their bit weights. The active count is 20. lowest lane ID satisfying P among participants = 5; true-path mask as an unsigned integer = 2236960; active lanes failing P = 15; lanes taking P = 5.

### 38. C

Bank indices repeat every 32/gcd(16,32)=2 lanes. Thus 2 banks serve 11 requests in 6 rounds. service rounds = 6.

### 39. A

Count unique floor((18+1*lane)/8) values. The 4 sectors contain 128 bytes for 92 useful bytes. total sector bytes = 128.

### 40. ABCD

There are 63 rows at 64 bytes each. Padding alone adds 1260 bytes. unpadded bytes across all arrays = 2772; padding bytes in total = 1260; bytes for all arrays = 4032; row stride in bytes = 64.

### 41. A

Pointer offsets are in elements. Multiply offsets and count by 4 to obtain bytes. Source is h. source byte offset = 64.

### 42. ABCD

Row-major offset = 6*19+18; column-major offset = 18*18+6. Multiply by four for bytes. column-major element offset = 330; row-major byte offset = 528; matrix size in bytes = 1368; row-major element offset = 132.

### 43. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['H->E', 'A->X']. immediate dominator of Z = X, immediate postdominator of J = E immediate postdominator of J = E.

### 44. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['F->D']. immediate dominator of A = F, immediate postdominator of V = F immediate postdominator of V = F.

### 45. A

Net growth per split is 3-1=2. Peak = 56; final depth = 40. final depth = 40.

### 46. B

Count unique floor((8+5*lane)/8) values. The 13 sectors contain 416 bytes for 84 useful bytes. total sector bytes = 416.

### 47. D

The staged shape is 24 by 26. Subtract 288 interior elements to isolate the halo. halo elements = 336.

### 48. D

Each period of 2 selects 1 lanes for f. Counts by warp are [16, 16, 16]. threads calling f in the last warp = 16.

### 49. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['A->J', 'P->R']. immediate dominator of T = J, immediate postdominator of P = H immediate postdominator of P = H.

### 50. AC

Useful slots = 32*5+18*7+14*3 = 328; issued instructions = 15. useful lane-instructions = 328, inactive lane slots = 152, utilization in percent (floor) = 68, warp instructions issued = 15.
