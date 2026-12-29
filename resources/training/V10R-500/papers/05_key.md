# Practice 05 · Answer key

### 1. A

All participating block threads must reach the block barrier.

### 2. A

Slide the three weights across successive windows. Weighted sums are [104, 38, 98]. output at index 1 = 38.

### 3. B

Block limits from slots, threads, registers and shared memory are [16, 16, 28, 4]. Minimum 4 gives 384 resident threads. resident blocks = 4.

### 4. D

Each block allocates 13 warps with 3 idle slots in its last warp. Blocks cannot share warps. idle slots across the grid = 36.

### 5. C

Each block allocates 10 warps with 16 idle slots in its last warp. Blocks cannot share warps. idle slots across the grid = 352.

### 6. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['K->Y']. immediate dominator of J = V, immediate postdominator of G = Y immediate dominator of J = V.

### 7. A

Block limits from slots, threads, registers and shared memory are [16, 8, 10, 6]. Minimum 6 gives 1536 resident threads. resident blocks = 6.

### 8. D

Count unique floor((14+8*lane)/8) values. The 16 sectors contain 512 bytes for 64 useful bytes. distinct sectors = 16.

### 9. B

Each period of 5 selects 1 lanes for f. Counts by warp are [7, 6]. threads calling g = 51.

### 10. D

Rank = 15*25+6 = 381. Divide by 32 for warp index and take remainder for lane. linear thread rank = 381.

### 11. ABCD

Bank indices repeat every 32/gcd(23,32)=32 lanes. Thus 14 banks serve 14 requests in 1 rounds. last lane bank ID = 18; unused banks = 18; banks used = 14; service rounds = 1.

### 12. ABCD

True lanes are [8, 11, 14, 17, 20]; combine their bit weights. The active count is 13. lanes taking P = 5; true-path mask as an unsigned integer = 1198336; lowest lane ID satisfying P among participants = 8; active lanes failing P = 8.

### 13. A

Useful slots = 32*6+24*6+8*4 = 368; issued instructions = 16. useful lane-instructions = 368.

### 14. D

Net growth per split is 3-1=2. Peak = 28; final depth = 24. peak depth = 28.

### 15. A

There are 162 rows at 68 bytes each. Padding alone adds 1296 bytes. bytes for all arrays = 11016.

### 16. D

Row-major offset = 15*19+12; column-major offset = 12*24+15. Multiply by four for bytes. row-major element offset = 297.

### 17. D

Each period of 8 selects 4 lanes for f. Counts by warp are [16, 16, 16, 16, 16]. threads calling g = 80.

### 18. D

True lanes are [7, 14, 21]; combine their bit weights. The active count is 22. true-path mask as an unsigned integer = 2113664.

### 19. C

A, B and C partition lanes into [0,10), [10,19), [19,32). D excludes the first 6. calls to B = 9.

### 20. B

Grid = 13 by 5. Launched = 33280; valid = 31442. Bottom-right block covers 14 by 15. threads in the bottom-right block that skip work = 302.

### 21. B

Bank indices repeat every 32/gcd(37,32)=32 lanes. Thus 22 banks serve 22 requests in 1 rounds. banks used = 22.

### 22. ACD

16*13=208 threads need ceil(208/32)=7 warps. warps after packing = 7; active threads after regrouping = 208; warp issues saved per instruction = 9; unused slots after packing = 16.

### 23. BD

14 outputs each use 4 products and 3 additions. output elements = 14; scalar multiplies = 56; entries in matrix A = 28; scalar additions = 42.

### 24. ABD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['R->M']. immediate dominator of V = M, immediate postdominator of E = M immediate dominator of V = M, immediate postdominator of E = M, back edges (target dominates source) = 1, nodes with two outgoing edges = 2.

### 25. A

Grid = 41 by 14. Launched = 18368; valid = 17875. Bottom-right block covers 5 by 3. threads in the bottom-right block that skip work = 17.

### 26. ABC

Grid = 13 by 8. Launched = 26624; valid = 25668. Bottom-right block covers 15 by 12. unused threads = 956; valid threads in the bottom-right block = 180; threads in the bottom-right block that skip work = 76; threads launched = 26624.

### 27. D

Count unique floor((6+2*lane)/8) values. The 4 sectors contain 128 bytes for 52 useful bytes. distinct sectors = 4.

### 28. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of N = W, immediate postdominator of T = G immediate dominator of N = W.

### 29. A

The peek variant leaves the error state unchanged.

### 30. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of V = D, immediate postdominator of Z = P immediate dominator of V = D.

### 31. C

96 global loads replace 288 reads. There are 6 load barriers and 5 reuse barriers. barrier phases = 11.

### 32. D

Grid = 49 by 14. Launched = 87808; valid = 81270. Bottom-right block covers 6 by 1. threads in the bottom-right block that skip work = 122.

### 33. AD

Grid = 36 by 29. Launched = 66816; valid = 65088. Bottom-right block covers 16 by 1. unused threads = 1728, valid threads in the bottom-right block = 16, blocks launched = 1044, threads launched = 66816, threads in the bottom-right block that skip work = 48.

### 34. ABCD

Row-major offset = 1*12+7; column-major offset = 7*3+1. Multiply by four for bytes. matrix size in bytes = 144; row-major element offset = 19; row-major byte offset = 76; column-major element offset = 22.

### 35. A

Count unique floor((20+6*lane)/8) values. The 15 sectors contain 480 bytes for 76 useful bytes. distinct sectors = 15.

### 36. ABD

The array is private to one thread. Each copy occupies 96 bytes, so 96 copies occupy 9216 bytes. combined array bytes = 9216, array bytes per thread = 96, distinct array elements accessed if every thread reads its own element 0 = 96, total private array elements allocated = 2304.

### 37. ABD

A, B and C partition lanes into [0,16), [16,26), [26,32). D excludes the first 4. calls to B = 10, calls to C = 6, calls to D = 28, calls to A = 16.

### 38. D

Bank indices repeat every 32/gcd(3,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. banks used = 32.

### 39. C

Useful slots = 32*6+12*9+20*4 = 380; issued instructions = 19. useful lane-instructions = 380.

### 40. C

Ascend C targets Ascend AI processors.

### 41. D

Bank indices repeat every 32/gcd(56,32)=4 lanes. Thus 4 banks serve 32 requests in 8 rounds. banks used = 4.

### 42. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['R->T']. immediate dominator of T = V, immediate postdominator of R = H immediate dominator of T = V.

### 43. D

Each slice has 1024 elements. Multiply by core ID for the starting index, or by 4 for slice bytes. element offset for core 3 = 3072.

### 44. ABCD

Regrouping changes occupancy of lane slots under the ideal model, not the work assigned to each thread.

### 45. ABCD

A, B and C partition lanes into [0,9), [9,21), [21,32). D excludes the first 3. calls to B = 12; calls to C = 11; calls to D = 29; calls to A = 9.

### 46. B

The staged shape is 10 by 24. Subtract 72 interior elements to isolate the halo. staged elements = 240.

### 47. C

Pointer offsets are in elements. Multiply offsets and count by 8 to obtain bytes. Source is d. cudaMemcpy byte count = 5768.

### 48. ABC

Bank indices repeat every 32/gcd(53,32)=32 lanes. Thus 25 banks serve 25 requests in 1 rounds. banks used = 25, service rounds = 1, last lane bank ID = 31, unused banks = 7.

### 49. D

Spills may introduce local loads and stores.

### 50. AC

33 outputs each use 5 products and 4 additions. output elements = 33; scalar multiplies = 165; scalar additions = 132; entries in matrix A = 55.
