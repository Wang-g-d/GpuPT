# Practice 03 · Answer key

### 1. A

FreeTensor returns the buffer for later allocations.

### 2. A

There are 136 rows at 44 bytes each. Padding alone adds 3264 bytes. row stride in bytes = 44.

### 3. B

Each period of 7 selects 1 lanes for f. Counts by warp are [5, 5, 4, 5, 4]. threads calling f in the last warp = 4.

### 4. AC

A, B and C partition lanes into [0,15), [15,20), [20,32). D excludes the first 3. calls to A = 15; calls to C = 12; calls to B = 5; calls to D = 29.

### 5. C

Slide the three weights across successive windows. Weighted sums are [62, 54, 142]. output at index 2 = 142.

### 6. C

Count unique floor((15+4*lane)/8) values. The 8 sectors contain 256 bytes for 56 useful bytes. useful percentage rounded down = 21.

### 7. D

There are 95 rows at 24 bytes each. Padding alone adds 1140 bytes. row stride in bytes = 24.

### 8. D

Each block allocates 9 warps with 1 idle slots in its last warp. Blocks cannot share warps. fully populated warps across the grid = 32.

### 9. ABCD

The first argument is the destination and the second is the source. The size is in bytes.

### 10. A

The immediate dominator is the parent in the dominator tree.

### 11. C

All consumers must finish before the next overwrite.

### 12. C

Grid = 45 by 8. Launched = 46080; valid = 45045. Bottom-right block covers 11 by 7. blocks launched = 360.

### 13. C

A, B and C partition lanes into [0,14), [14,27), [27,32). D excludes the first 4. calls to D = 28.

### 14. ABD

Grid = 8 by 15. Launched = 30720; valid = 26775. Bottom-right block covers 1 by 7. unused threads = 3945, valid threads in the bottom-right block = 7, blocks launched = 120, threads launched = 30720, threads in the bottom-right block that skip work = 249.

### 15. B

Rank = 1*24+23 = 47. Divide by 32 for warp index and take remainder for lane. warps allocated to the block = 11.

### 16. BC

14*14=196 threads need ceil(196/32)=7 warps. warps after packing = 7, unused slots after packing = 28, warp issues saved per instruction = 7, active threads after regrouping = 196.

### 17. B

Bank indices repeat every 32/gcd(45,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. last lane bank ID = 7.

### 18. D

Block limits from slots, threads, registers and shared memory are [16, 8, 8, 3]. Minimum 3 gives 576 resident threads. occupancy in percent rounded down = 37.

### 19. ABCD

Block limits from slots, threads, registers and shared memory are [16, 24, 25, 2]. Minimum 2 gives 128 resident threads. resident warps = 4; resident blocks = 2; registers allocated per block = 2560; occupancy in percent rounded down = 8.

### 20. D

Net growth per split is 3-1=2. Peak = 21; final depth = 16. net increase from start to finish = 5.

### 21. D

The staged shape is 8 by 7. Subtract 12 interior elements to isolate the halo. input bytes = 224.

### 22. C

Each block allocates 13 warps with 2 idle slots in its last warp. Blocks cannot share warps. fully populated warps across the grid = 276.

### 23. ABC

There are 96 rows at 60 bytes each. Padding alone adds 1536 bytes. bytes for all arrays = 5760, padding bytes in total = 1536, row stride in bytes = 60, unpadded bytes across all arrays = 4224.

### 24. B

Grid = 21 by 46. Launched = 30912; valid = 30576. Bottom-right block covers 8 by 2. blocks launched = 966.

### 25. AD

Count unique floor((17+1*lane)/8) values. The 2 sectors contain 64 bytes for 52 useful bytes. distinct sectors = 2, total sector bytes = 64, useful percentage rounded down = 81, byte offset of final active lane = 116.

### 26. C

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of M = B, immediate postdominator of F = R back edges (target dominates source) = 0.

### 27. C

Bank indices repeat every 32/gcd(9,32)=32 lanes. Thus 15 banks serve 15 requests in 1 rounds. last lane bank ID = 9.

### 28. BCD

True lanes are [11, 21]; combine their bit weights. The active count is 16. true-path mask as an unsigned integer = 2099200; lowest lane ID satisfying P among participants = 11; active lanes failing P = 14; lanes taking P = 2.

### 29. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of K = L, immediate postdominator of L = K back edges (target dominates source) = 0.

### 30. C

306 global loads replace 2142 reads. There are 17 load barriers and 16 reuse barriers. global reads saved vs uncached direct reads = 1836.

### 31. CD

Each slice has 960 elements. Multiply by core ID for the starting index, or by 2 for slice bytes. element offset for core 17 = 16320; bytes read per core = 1920; bytes for two input tiles = 256; CopyIn calls across all cores = 375.

### 32. C

Pointer offsets are in elements. Multiply offsets and count by 2 to obtain bytes. Source is h. destination byte offset = 26.

### 33. ABCD

Compile-time placement choices do not change logical scope.

### 34. C

Count unique floor((7+3*lane)/8) values. The 10 sectors contain 320 bytes for 100 useful bytes. useful percentage rounded down = 31.

### 35. D

Slide the three weights across successive windows. Weighted sums are [176, 108, 62]. output at index 2 = 62.

### 36. ABCD

Net growth per split is 3-1=2. Peak = 28; final depth = 26. new entries pushed before pops, counting all insertions = 15; net increase from start to finish = 8; peak depth = 28; final depth = 26.

### 37. BCD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['C->V']. immediate dominator of J = V, immediate postdominator of J = C immediate dominator of J = V, immediate postdominator of J = C, back edges (target dominates source) = 1, nodes with two outgoing edges = 2.

### 38. A

156 global loads replace 936 reads. There are 13 load barriers and 12 reuse barriers. global reads saved vs uncached direct reads = 780.

### 39. B

14*17=238 threads need ceil(238/32)=8 warps. warp issues saved per instruction = 6.

### 40. A

The array is private to one thread. Each copy occupies 104 bytes, so 256 copies occupy 26624 bytes. distinct array elements accessed if every thread reads its own element 0 = 256.

### 41. D

24 outputs each use 3 products and 2 additions. output elements = 24.

### 42. ABD

Row-major offset = 4*9+3; column-major offset = 3*23+4. Multiply by four for bytes. matrix size in bytes = 828; row-major element offset = 39; row-major byte offset = 156; column-major element offset = 73.

### 43. C

Grid = 21 by 18. Launched = 96768; valid = 89700. Bottom-right block covers 10 by 2. blocks launched = 378.

### 44. A

9*12=108 threads need ceil(108/32)=4 warps. warp issues saved per instruction = 5.

### 45. C

Each period of 8 selects 1 lanes for f. Counts by warp are [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]. threads calling f in the last warp = 4.

### 46. C

Lane numbers are zero based and map directly to bit positions.

### 47. ABCD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['M->D']. immediate dominator of N = X, immediate postdominator of N = D back edges (target dominates source) = 1; immediate dominator of N = X; immediate postdominator of N = D; nodes with two outgoing edges = 2.

### 48. B

Useful slots = 32*8+3*26+29*10 = 624; issued instructions = 44. utilization in percent (floor) = 44.

### 49. B

Row-major offset = 21*17+6; column-major offset = 6*26+21. Multiply by four for bytes. row-major byte offset = 1452.

### 50. B

Grid = 11 by 36. Launched = 12672; valid = 11985. Bottom-right block covers 5 by 1. blocks launched = 396.
