# Practice 02 · Answer key

### 1. A

Pointer offsets are in elements. Multiply offsets and count by 4 to obtain bytes. Source is d. source byte offset = 48.

### 2. B

Count unique floor((22+3*lane)/8) values. The 11 sectors contain 352 bytes for 112 useful bytes. total sector bytes = 352.

### 3. C

Slide the three weights across successive windows. Weighted sums are [103, 147, 120]. output at index 1 = 147.

### 4. A

30 outputs each use 12 products and 11 additions. scalar additions = 330.

### 5. C

Grid = 70 by 24. Launched = 53760; valid = 52546. Bottom-right block covers 7 by 2. valid threads in the bottom-right block = 14.

### 6. A

Each period of 4 selects 3 lanes for f. Counts by warp are [24, 24, 24]. threads calling g = 24.

### 7. B

Grid = 42 by 25. Launched = 33600; valid = 32398. Bottom-right block covers 6 by 1. valid threads in the bottom-right block = 6.

### 8. C

True lanes are [3, 11, 19]; combine their bit weights. The active count is 23. active lanes failing P = 20.

### 9. D

Block limits from slots, threads, registers and shared memory are [16, 8, 6, 9]. Minimum 6 gives 1536 resident threads. resident warps = 48.

### 10. ABCD

10 outputs each use 4 products and 3 additions. entries in matrix A = 20; output elements = 10; scalar additions = 30; scalar multiplies = 40.

### 11. ABCD

Grid = 39 by 23. Launched = 114816; valid = 112911. Bottom-right block covers 9 by 7. threads launched = 114816; blocks launched = 897; valid threads in the bottom-right block = 63; threads in the bottom-right block that skip work = 65.

### 12. A

Bank indices repeat every 32/gcd(61,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. service rounds = 1.

### 13. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['M->G']. immediate dominator of W = G, immediate postdominator of L = A immediate postdominator of L = A.

### 14. ACD

Binding describes a region. A transfer is needed to stage data for local use.

### 15. ABCD

Row-major offset = 13*3+1; column-major offset = 1*21+13. Multiply by four for bytes. column-major element offset = 34; row-major byte offset = 160; row-major element offset = 40; matrix size in bytes = 252.

### 16. AB

Each slice has 320 elements. Multiply by core ID for the starting index, or by 2 for slice bytes. element offset for core 7 = 2240, CopyIn calls across all cores = 110, bytes read per core = 640, bytes for two input tiles = 128.

### 17. C

Adjacent addresses fill fewer sectors.

### 18. B

3*18=54 threads need ceil(54/32)=2 warps. unused slots after packing = 10.

### 19. BCD

Spill traffic depends on code and use frequency, not only on a register count.

### 20. ABD

Count unique floor((20+7*lane)/8) values. The 5 sectors contain 160 bytes for 24 useful bytes. distinct sectors = 5; useful percentage rounded down = 15; total sector bytes = 160; byte offset of final active lane = 220.

### 21. B

The staged shape is 38 by 20. Subtract 88 interior elements to isolate the halo. halo elements = 672.

### 22. B

The staged shape is 26 by 23. Subtract 418 interior elements to isolate the halo. halo elements = 180.

### 23. D

Rank = 4*13+11 = 63. Divide by 32 for warp index and take remainder for lane. lane ID = 31.

### 24. B

Theoretical occupancy compares attainable resident warps to the hardware maximum.

### 25. BC

Rank = 9*10+8 = 98. Divide by 32 for warp index and take remainder for lane. linear thread rank = 98, lane ID = 2, warps allocated to the block = 4, warp index = 3.

### 26. A

There are 21 rows at 80 bytes each. Padding alone adds 420 bytes. padding bytes in total = 420.

### 27. ABCD

The array is private to one thread. Each copy occupies 36 bytes, so 192 copies occupy 6912 bytes. distinct array elements accessed if every thread reads its own element 0 = 192; array bytes per thread = 36; total private array elements allocated = 1728; combined array bytes = 6912.

### 28. D

A, B and C partition lanes into [0,15), [15,23), [23,32). D excludes the first 8. calls to C = 9.

### 29. C

Bank indices repeat every 32/gcd(38,32)=16 lanes. Thus 16 banks serve 26 requests in 2 rounds. service rounds = 2.

### 30. ABCD

Both indices must be in their corresponding half-open intervals.

### 31. B

Useful slots = 32*10+13*5+19*17 = 708; issued instructions = 32. inactive lane slots = 316.

### 32. ABC

The staged shape is 22 by 18. Subtract 32 interior elements to isolate the halo. staged elements = 396, halo elements = 364, input bytes = 1584, staged input width = 22.

### 33. ABCD

The radius expands the rectangle on both sides of each dimension, including corners.

### 34. B

Net growth per split is 3-1=2. Peak = 32; final depth = 24. final depth = 24.

### 35. D

Each period of 4 selects 3 lanes for f. Counts by warp are [24, 24, 24]. threads calling g = 24.

### 36. D

Rank = 2*9+0 = 18. Divide by 32 for warp index and take remainder for lane. lane ID = 18.

### 37. C

Reversing paths converts exit paths into entry paths.

### 38. D

275 global loads replace 2475 reads. There are 25 load barriers and 24 reuse barriers. global word loads = 275.

### 39. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['D->V', 'X->E']. immediate dominator of V = K, immediate postdominator of Z = E immediate postdominator of Z = E.

### 40. B

There are 72 rows at 68 bytes each. Padding alone adds 1152 bytes. padding bytes in total = 1152.

### 41. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['V->H']. immediate dominator of H = Z, immediate postdominator of V = W immediate postdominator of V = W.

### 42. ACD

Grid = 9 by 38. Launched = 10944; valid = 9880. Bottom-right block covers 1 by 4. unused threads = 1064, valid threads in the bottom-right block = 4, blocks launched = 342, threads launched = 10944, threads in the bottom-right block that skip work = 28.

### 43. ACD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['K->G', 'H->N']. immediate dominator of U = G, immediate postdominator of K = H immediate dominator of U = G, immediate postdominator of K = H, back edges (target dominates source) = 2, nodes with two outgoing edges = 3.

### 44. B

4*3=12 threads need ceil(12/32)=1 warps. unused slots after packing = 20.

### 45. D

Typed pointer arithmetic scales by element size.

### 46. B

Net growth per split is 3-1=2. Peak = 42; final depth = 29. final depth = 29.

### 47. A

An inactive slot issues no useful lane work.

### 48. B

Each block allocates 6 warps with 28 idle slots in its last warp. Blocks cannot share warps. idle slots across the grid = 728.

### 49. C

Convolution reverses the kernel relative to correlation.

### 50. D

Each block allocates 4 warps with 14 idle slots in its last warp. Blocks cannot share warps. idle slots across the grid = 56.
