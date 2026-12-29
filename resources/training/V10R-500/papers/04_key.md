# Practice 04 · Answer key

### 1. B

Block limits from slots, threads, registers and shared memory are [16, 16, 28, 4]. Minimum 4 gives 384 resident threads. registers allocated per block = 2304.

### 2. B

14*28=392 threads need ceil(392/32)=13 warps. active threads after regrouping = 392.

### 3. D

Grid = 25 by 18. Launched = 115200; valid = 113685. Bottom-right block covers 27 by 7. threads launched = 115200.

### 4. ABD

Net growth per split is 3-1=2. Peak = 57; final depth = 43. peak depth = 57, final depth = 43, net increase from start to finish = 24, new entries pushed before pops, counting all insertions = 57.

### 5. A

Slide the three weights across successive windows. Weighted sums are [150, 147, 69]. output at index 0 = 150.

### 6. B

253 global loads replace 2530 reads. There are 23 load barriers and 22 reuse barriers. shared word reads = 2530.

### 7. B

Grid = 29 by 10. Launched = 74240; valid = 71890. Bottom-right block covers 7 by 14. threads launched = 74240.

### 8. C

Each slice has 512 elements. Multiply by core ID for the starting index, or by 2 for slice bytes. bytes for two input tiles = 256.

### 9. A

There are 34 rows at 52 bytes each. Padding alone adds 272 bytes. unpadded bytes across all arrays = 1496.

### 10. ABCD

The staged shape is 31 by 35. Subtract 165 interior elements to isolate the halo. staged input width = 31; halo elements = 920; input bytes = 4340; staged elements = 1085.

### 11. D

Each period of 10 selects 8 lanes for f. Counts by warp are [26, 26, 26, 26, 24, 26]. threads calling f = 154.

### 12. C

52 outputs each use 5 products and 4 additions. entries in matrix A = 65.

### 13. D

A, B and C partition lanes into [0,11), [11,24), [24,32). D excludes the first 5. calls to A = 11.

### 14. CD

Useful slots = 32*10+19*14+13*4 = 638; issued instructions = 28. inactive lane slots = 258; useful lane-instructions = 638; warp instructions issued = 28; utilization in percent (floor) = 71.

### 15. C

Completion must precede the host read.

### 16. ABCD

Count unique floor((18+8*lane)/8) values. The 21 sectors contain 672 bytes for 84 useful bytes. total sector bytes = 672; distinct sectors = 21; byte offset of final active lane = 712; useful percentage rounded down = 12.

### 17. A

Net growth per split is 3-1=2. Peak = 30; final depth = 22. new entries pushed before pops, counting all insertions = 24.

### 18. A

An identical read address can be broadcast.

### 19. C

Static indices permit individual elements to be tracked.

### 20. BC

Both paths go through P and J, but either branch can be bypassed.

### 21. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['K->Y']. immediate dominator of Y = E, immediate postdominator of G = B nodes with two outgoing edges = 3.

### 22. A

Each block allocates 13 warps with 21 idle slots in its last warp. Blocks cannot share warps. allocated warps across the grid = 182.

### 23. BC

Count unique floor((9+8*lane)/8) values. The 24 sectors contain 768 bytes for 96 useful bytes. total sector bytes = 768; byte offset of final active lane = 772; distinct sectors = 24; useful percentage rounded down = 12.

### 24. C

Grid = 17 by 19. Launched = 41344; valid = 38860. Bottom-right block covers 12 by 1. threads launched = 41344.

### 25. B

Bank indices repeat every 32/gcd(28,32)=8 lanes. Thus 8 banks serve 20 requests in 3 rounds. unused banks = 24.

### 26. C

Bank indices repeat every 32/gcd(64,32)=1 lanes. Thus 1 banks serve 32 requests in 32 rounds. unused banks = 31.

### 27. C

A, B and C partition lanes into [0,15), [15,26), [26,32). D excludes the first 8. calls to A = 15.

### 28. D

Grid = 25 by 18. Launched = 28800; valid = 27255. Bottom-right block covers 11 by 1. threads launched = 28800.

### 29. ABCD

210 global loads replace 1680 reads. There are 14 load barriers and 13 reuse barriers. global word loads = 210; barrier phases = 27; shared word reads = 1680; global reads saved vs uncached direct reads = 1470.

### 30. A

Slide the three weights across successive windows. Weighted sums are [145, 43, 111]. output at index 0 = 145.

### 31. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['K->F']. immediate dominator of Z = F, immediate postdominator of K = N nodes with two outgoing edges = 2.

### 32. ABCD

Count unique floor((6+8*lane)/8) values. The 3 sectors contain 96 bytes for 12 useful bytes. byte offset of final active lane = 88; total sector bytes = 96; distinct sectors = 3; useful percentage rounded down = 12.

### 33. A

Useful slots = 32*8+19*21+13*5 = 720; issued instructions = 34. warp instructions issued = 34.

### 34. CD

115 global loads replace 575 reads. There are 23 load barriers and 22 reuse barriers. barrier phases = 45, global word loads = 115, global reads saved vs uncached direct reads = 460, shared word reads = 575.

### 35. D

Tiling limits per-step local storage.

### 36. A

Divergence concerns different paths within a warp.

### 37. AD

Pointer offsets are in elements. Multiply offsets and count by 8 to obtain bytes. Source is h. cudaMemcpy byte count = 3552, source byte offset = 96, destination byte offset = 32, elements in the interval being copied = 444.

### 38. ABCD

True lanes are [9, 19, 29]; combine their bit weights. The active count is 23. active lanes failing P = 20; lanes taking P = 3; lowest lane ID satisfying P among participants = 9; true-path mask as an unsigned integer = 537395712.

### 39. ABCD

Row-major offset = 20*19+8; column-major offset = 8*22+20. Multiply by four for bytes. row-major byte offset = 1552; row-major element offset = 388; column-major element offset = 196; matrix size in bytes = 1672.

### 40. A

Bank indices repeat every 32/gcd(44,32)=8 lanes. Thus 8 banks serve 19 requests in 3 rounds. unused banks = 24.

### 41. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['A->G']. immediate dominator of J = G, immediate postdominator of J = A nodes with two outgoing edges = 3.

### 42. D

Net growth per split is 3-1=2. Peak = 35; final depth = 32. new entries pushed before pops, counting all insertions = 30.

### 43. B

Rank = 1*20+1 = 21. Divide by 32 for warp index and take remainder for lane. warp index = 0.

### 44. C

121 outputs each use 17 products and 16 additions. entries in matrix A = 187.

### 45. D

Block limits from slots, threads, registers and shared memory are [16, 21, 14, 4]. Minimum 4 gives 384 resident threads. registers allocated per block = 4608.

### 46. BCD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['C->A']. immediate dominator of C = V, immediate postdominator of V = C immediate dominator of C = V, immediate postdominator of V = C, back edges (target dominates source) = 1, nodes with two outgoing edges = 2.

### 47. B

Each period of 11 selects 10 lanes for f. Counts by warp are [30, 29, 29, 29, 29]. threads calling f = 146.

### 48. C

Each block allocates 4 warps with 8 idle slots in its last warp. Blocks cannot share warps. allocated warps across the grid = 100.

### 49. D

The array is private to one thread. Each copy occupies 36 bytes, so 96 copies occupy 3456 bytes. total private array elements allocated = 864.

### 50. AC

Grid = 43 by 19. Launched = 52288; valid = 51000. Bottom-right block covers 4 by 6. unused threads = 1288, valid threads in the bottom-right block = 24, blocks launched = 817, threads launched = 52288, threads in the bottom-right block that skip work = 40.
