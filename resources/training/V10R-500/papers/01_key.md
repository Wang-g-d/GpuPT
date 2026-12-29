# Practice 01 · Answer key

### 1. ABCD

A zero-padded tile needs defined inputs and a consistent barrier, even for threads without valid output.

### 2. D

Count unique floor((19+3*lane)/8) values. The 3 sectors contain 96 bytes for 28 useful bytes. distinct sectors = 3.

### 3. AB

Useful slots = 32*3+19*17+13*17 = 640; issued instructions = 37. useful lane-instructions = 640, inactive lane slots = 544, utilization in percent (floor) = 54, warp instructions issued = 37.

### 4. AB

The launch and the asynchronous execution are separate. Peeking does not clear the error state.

### 5. B

True lanes are [11, 19]; combine their bit weights. The active count is 19. true-path mask as an unsigned integer = 526336.

### 6. ABCD

Buffering enables overlap without guaranteeing it. Concurrently live payloads need distinct storage.

### 7. B

Grid = 21 by 6. Launched = 32256; valid = 29670. Bottom-right block covers 5 by 6. unused threads = 2586.

### 8. C

Slide the three weights across successive windows. Weighted sums are [173, 190, 164]. output at index 0 = 173.

### 9. B

The staged shape is 33 by 19. Subtract 275 interior elements to isolate the halo. staged elements = 627.

### 10. ABCD

Pointer offsets are in elements. Multiply offsets and count by 4 to obtain bytes. Source is d. elements in the interval being copied = 549; destination byte offset = 24; cudaMemcpy byte count = 2196; source byte offset = 40.

### 11. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of U = T, immediate postdominator of T = B immediate dominator of U = T.

### 12. A

Grid = 99 by 25. Launched = 79200; valid = 78408. Bottom-right block covers 8 by 3. unused threads = 792.

### 13. ABCD

Predication conditions each lane's write independently.

### 14. C

True lanes are [10, 14, 18, 22, 26]; combine their bit weights. The active count is 21. true-path mask as an unsigned integer = 71582720.

### 15. B

Bank indices repeat every 32/gcd(53,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. banks used = 32.

### 16. D

Net growth per split is 3-1=2. Peak = 47; final depth = 45. peak depth = 47.

### 17. C

Each block allocates 20 warps with 27 idle slots in its last warp. Blocks cannot share warps. allocated warps across the grid = 340.

### 18. ABD

Bank indices repeat every 32/gcd(38,32)=16 lanes. Thus 16 banks serve 21 requests in 2 rounds. banks used = 16, service rounds = 2, last lane bank ID = 10, unused banks = 16.

### 19. ABCD

18*7=126 threads need ceil(126/32)=4 warps. warp issues saved per instruction = 14; unused slots after packing = 2; warps after packing = 4; active threads after regrouping = 126.

### 20. C

Grid = 4 by 9. Launched = 9216; valid = 6762. Bottom-right block covers 2 by 5. unused threads = 2454.

### 21. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of Y = U, immediate postdominator of B = G immediate dominator of Y = U.

### 22. C

Consecutive row starts differ by the row length.

### 23. BCD

Address coverage is fixed, but an individual lane may read a different element.

### 24. D

The staged shape is 18 by 31. Subtract 114 interior elements to isolate the halo. staged elements = 558.

### 25. C

Rank = 7*20+1 = 141. Divide by 32 for warp index and take remainder for lane. linear thread rank = 141.

### 26. C

Bank indices repeat every 32/gcd(16,32)=2 lanes. Thus 2 banks serve 23 requests in 12 rounds. banks used = 2.

### 27. CD

208 outputs each use 4 products and 3 additions. scalar multiplies = 832, scalar additions = 624, output elements = 208, entries in matrix A = 104.

### 28. ABCD

The new minimum of the block bounds cannot increase when one bound decreases.

### 29. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of X = H, immediate postdominator of A = N immediate dominator of X = H.

### 30. C

Count unique floor((26+6*lane)/8) values. The 11 sectors contain 352 bytes for 56 useful bytes. distinct sectors = 11.

### 31. B

Bank indices repeat every 32/gcd(63,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. banks used = 32.

### 32. AD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of L = G, immediate postdominator of N = V immediate dominator of L = G, immediate postdominator of N = V, back edges (target dominates source) = 0, nodes with two outgoing edges = 1.

### 33. D

Caching changes access behavior, not ownership.

### 34. D

A, B and C partition lanes into [0,11), [11,29), [29,32). D excludes the first 3. calls to B = 18.

### 35. A

Block limits from slots, threads, registers and shared memory are [16, 10, 10, 12]. Minimum 10 gives 1920 resident threads. resident blocks = 10.

### 36. C

The array is private to one thread. Each copy occupies 60 bytes, so 96 copies occupy 5760 bytes. combined array bytes = 5760.

### 37. ABCD

Dominance forces visits to v before u. The edge to v closes the cycle.

### 38. C

There are 108 rows at 68 bytes each. Padding alone adds 2160 bytes. bytes for all arrays = 7344.

### 39. B

The stride equals the number of launched threads.

### 40. C

Net growth per split is 3-1=2. Peak = 44; final depth = 33. peak depth = 44.

### 41. A

30 outputs each use 6 products and 5 additions. scalar multiplies = 180.

### 42. C

Each period of 6 selects 3 lanes for f. Counts by warp are [17, 16, 15, 17, 16, 15, 17, 16, 15, 17, 16, 15]. threads calling f = 192.

### 43. B

Each period of 4 selects 3 lanes for f. Counts by warp are [24, 24, 24, 24]. threads calling f = 96.

### 44. C

Row-major offset = 2*14+2; column-major offset = 2*4+2. Multiply by four for bytes. row-major element offset = 30.

### 45. A

Useful slots = 32*5+5*10+27*8 = 426; issued instructions = 23. useful lane-instructions = 426.

### 46. ABD

Grid = 18 by 16. Launched = 36864; valid = 35658. Bottom-right block covers 11 by 6. unused threads = 1206, valid threads in the bottom-right block = 66, blocks launched = 288, threads launched = 36864, threads in the bottom-right block that skip work = 62.

### 47. D

96 global loads replace 192 reads. There are 16 load barriers and 15 reuse barriers. barrier phases = 31.

### 48. B

Each slice has 704 elements. Multiply by core ID for the starting index, or by 4 for slice bytes. element offset for core 13 = 9152.

### 49. A

Rank = 6*17+5 = 107. Divide by 32 for warp index and take remainder for lane. linear thread rank = 107.

### 50. A

18*21=378 threads need ceil(378/32)=12 warps. warps after packing = 12.
