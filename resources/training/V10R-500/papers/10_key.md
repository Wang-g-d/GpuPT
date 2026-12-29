# Practice 10 · Answer key

### 1. A

Each block allocates 4 warps with 28 idle slots in its last warp. Blocks cannot share warps. allocated warps across the grid = 64.

### 2. AB

Net growth per split is 3-1=2. Peak = 39; final depth = 29. peak depth = 39; net increase from start to finish = 14; new entries pushed before pops, counting all insertions = 36; final depth = 29.

### 3. C

70 global loads replace 280 reads. There are 14 load barriers and 13 reuse barriers. global word loads = 70.

### 4. C

54 outputs each use 3 products and 2 additions. scalar additions = 108.

### 5. A

Block limits from slots, threads, registers and shared memory are [16, 32, 32, 6]. Minimum 6 gives 384 resident threads. resident warps = 12.

### 6. D

Bank indices repeat every 32/gcd(26,32)=16 lanes. Thus 16 banks serve 32 requests in 2 rounds. service rounds = 2.

### 7. C

The array is private to one thread. Each copy occupies 68 bytes, so 160 copies occupy 10880 bytes. array bytes per thread = 68.

### 8. D

Count unique floor((10+8*lane)/8) values. The 17 sectors contain 544 bytes for 68 useful bytes. total sector bytes = 544.

### 9. B

Each block allocates 11 warps with 13 idle slots in its last warp. Blocks cannot share warps. allocated warps across the grid = 143.

### 10. ACD

Pointer offsets are in elements. Multiply offsets and count by 8 to obtain bytes. Source is d. source byte offset = 144; elements in the interval being copied = 436; destination byte offset = 64; cudaMemcpy byte count = 3488.

### 11. B

Rank = 4*11+2 = 46. Divide by 32 for warp index and take remainder for lane. lane ID = 14.

### 12. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['W->G']. immediate dominator of X = G, immediate postdominator of K = U immediate postdominator of K = U.

### 13. D

Grid = 3 by 16. Launched = 3072; valid = 3072. Bottom-right block covers 16 by 4. threads in the bottom-right block that skip work = 0.

### 14. BC

A, B and C partition lanes into [0,12), [12,20), [20,32). D excludes the first 1. calls to D = 31; calls to A = 12; calls to C = 12; calls to B = 8.

### 15. D

Net growth per split is 3-1=2. Peak = 23; final depth = 20. final depth = 20.

### 16. D

Each period of 6 selects 4 lanes for f. Counts by warp are [22, 22, 20, 22]. threads calling f = 86.

### 17. ABCD

Count unique floor((13+3*lane)/8) values. The 8 sectors contain 256 bytes for 80 useful bytes. total sector bytes = 256; useful percentage rounded down = 31; byte offset of final active lane = 280; distinct sectors = 8.

### 18. A

Useful slots = 32*2+11*17+21*13 = 524; issued instructions = 32. inactive lane slots = 500.

### 19. A

Row-major offset = 14*14+11; column-major offset = 11*18+14. Multiply by four for bytes. column-major element offset = 212.

### 20. B

Each slice has 640 elements. Multiply by core ID for the starting index, or by 2 for slice bytes. CopyIn calls across all cores = 180.

### 21. A

Grid = 45 by 5. Launched = 28800; valid = 23628. Bottom-right block covers 6 by 2. threads in the bottom-right block that skip work = 116.

### 22. A

10*12=120 threads need ceil(120/32)=4 warps. unused slots after packing = 8.

### 23. ABD

A, B and C partition lanes into [0,12), [12,26), [26,32). D excludes the first 6. calls to B = 14, calls to C = 6, calls to D = 26, calls to A = 12.

### 24. C

The array is private to one thread. Each copy occupies 44 bytes, so 320 copies occupy 14080 bytes. array bytes per thread = 44.

### 25. D

A, B and C partition lanes into [0,16), [16,20), [20,32). D excludes the first 3. calls to C = 12.

### 26. D

Slide the three weights across successive windows. Weighted sums are [169, 197, 141]. output at index 0 = 169.

### 27. D

120 outputs each use 3 products and 2 additions. scalar additions = 240.

### 28. ABCD

There are 78 rows at 56 bytes each. Padding alone adds 1248 bytes. padding bytes in total = 1248; bytes for all arrays = 4368; unpadded bytes across all arrays = 3120; row stride in bytes = 56.

### 29. AB

The staged shape is 25 by 9. Subtract 105 interior elements to isolate the halo. staged elements = 225, halo elements = 120, input bytes = 900, staged input width = 25.

### 30. C

Count unique floor((7+6*lane)/8) values. The 4 sectors contain 128 bytes for 20 useful bytes. total sector bytes = 128.

### 31. A

Block limits from slots, threads, registers and shared memory are [16, 9, 17, 18]. Minimum 9 gives 1440 resident threads. resident warps = 45.

### 32. ABCD

Each slice has 384 elements. Multiply by core ID for the starting index, or by 2 for slice bytes. element offset for core 20 = 7680; bytes for two input tiles = 128; CopyIn calls across all cores = 300; bytes read per core = 768.

### 33. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['V->C']. immediate dominator of V = C, immediate postdominator of C = V immediate postdominator of C = V.

### 34. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['K->F']. immediate dominator of M = F, immediate postdominator of K = H immediate postdominator of K = H.

### 35. A

Bank indices repeat every 32/gcd(13,32)=32 lanes. Thus 25 banks serve 25 requests in 1 rounds. service rounds = 1.

### 36. C

Bank indices repeat every 32/gcd(51,32)=32 lanes. Thus 13 banks serve 13 requests in 1 rounds. service rounds = 1.

### 37. B

6*6=36 threads need ceil(36/32)=2 warps. unused slots after packing = 28.

### 38. A

True lanes are [5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27]; combine their bit weights. The active count is 24. active lanes failing P = 12.

### 39. D

Bank indices repeat every 32/gcd(31,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. service rounds = 1.

### 40. C

Each period of 6 selects 1 lanes for f. Counts by warp are [6, 5, 5, 6, 5, 5]. threads calling f = 32.

### 41. ABC

Rank = 5*8+1 = 41. Divide by 32 for warp index and take remainder for lane. warps allocated to the block = 4; lane ID = 9; warp index = 1; linear thread rank = 41.

### 42. BCD

84 outputs each use 3 products and 2 additions. scalar multiplies = 252, scalar additions = 168, output elements = 84, entries in matrix A = 42.

### 43. C

The staged shape is 21 by 29. Subtract 33 interior elements to isolate the halo. halo elements = 576.

### 44. ACD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['Y->T']. immediate dominator of G = T, immediate postdominator of V = G immediate dominator of G = T, immediate postdominator of V = G, back edges (target dominates source) = 1, nodes with two outgoing edges = 2.

### 45. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['L->F']. immediate dominator of P = L, immediate postdominator of C = L immediate postdominator of C = L.

### 46. ABCD

The staged shape is 13 by 24. Subtract 80 interior elements to isolate the halo. halo elements = 232; staged elements = 312; staged input width = 13; input bytes = 1248.

### 47. B

Grid = 61 by 13. Launched = 50752; valid = 49086. Bottom-right block covers 6 by 5. threads in the bottom-right block that skip work = 34.

### 48. BC

Grid = 59 by 26. Launched = 98176; valid = 95940. Bottom-right block covers 4 by 5. unused threads = 2236, valid threads in the bottom-right block = 20, blocks launched = 1534, threads launched = 98176, threads in the bottom-right block that skip work = 44.

### 49. A

Grid = 11 by 15. Launched = 42240; valid = 40341. Bottom-right block covers 19 by 7. threads in the bottom-right block that skip work = 123.

### 50. C

Pointer offsets are in elements. Multiply offsets and count by 4 to obtain bytes. Source is h. source byte offset = 12.
