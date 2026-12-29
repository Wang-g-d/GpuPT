# Practice 08 · Answer key

### 1. A

True lanes are [7, 12, 17, 22]; combine their bit weights. The active count is 21. lowest lane ID satisfying P among participants = 7.

### 2. B

Each slice has 448 elements. Multiply by core ID for the starting index, or by 4 for slice bytes. bytes for two input tiles = 256.

### 3. D

Grid = 24 by 26. Launched = 159744; valid = 154912. Bottom-right block covers 16 by 6. blocks launched = 624.

### 4. C

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['N->C', 'W->P']. immediate dominator of R = C, immediate postdominator of W = D nodes with two outgoing edges = 3.

### 5. ABCD

4*7=28 threads need ceil(28/32)=1 warps. unused slots after packing = 4; active threads after regrouping = 28; warp issues saved per instruction = 3; warps after packing = 1.

### 6. ABC

True lanes are [9, 15]; combine their bit weights. The active count is 15. lowest lane ID satisfying P among participants = 9; true-path mask as an unsigned integer = 33280; active lanes failing P = 13; lanes taking P = 2.

### 7. B

Pointer offsets are in elements. Multiply offsets and count by 2 to obtain bytes. Source is h. elements in the interval being copied = 81.

### 8. CD

Bank indices repeat every 32/gcd(48,32)=2 lanes. Thus 2 banks serve 21 requests in 11 rounds. banks used = 2, service rounds = 11, last lane bank ID = 8, unused banks = 30.

### 9. A

Bank indices repeat every 32/gcd(6,32)=16 lanes. Thus 16 banks serve 22 requests in 2 rounds. unused banks = 16.

### 10. AD

The staged shape is 25 by 31. Subtract 247 interior elements to isolate the halo. input bytes = 3100; staged elements = 775; staged input width = 25; halo elements = 528.

### 11. A

42 outputs each use 5 products and 4 additions. entries in matrix A = 35.

### 12. ACD

Grid = 12 by 8. Launched = 12288; valid = 11970. Bottom-right block covers 7 by 14. unused threads = 318, valid threads in the bottom-right block = 98, blocks launched = 96, threads launched = 12288, threads in the bottom-right block that skip work = 30.

### 13. ABCD

Block limits from slots, threads, registers and shared memory are [16, 6, 8, 7]. Minimum 6 gives 1920 resident threads. resident blocks = 6; occupancy in percent rounded down = 93; resident warps = 60; registers allocated per block = 7680.

### 14. A

CopyIn brings input data to local storage.

### 15. C

9*26=234 threads need ceil(234/32)=8 warps. active threads after regrouping = 234.

### 16. BD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['N->J', 'R->X']. immediate dominator of L = J, immediate postdominator of L = X immediate dominator of L = J, immediate postdominator of L = X, back edges (target dominates source) = 2, nodes with two outgoing edges = 3.

### 17. D

Count unique floor((23+6*lane)/8) values. The 10 sectors contain 320 bytes for 48 useful bytes. byte offset of final active lane = 356.

### 18. C

Useful slots = 32*7+13*19+19*17 = 794; issued instructions = 43. warp instructions issued = 43.

### 19. B

Row-major offset = 5*7+6; column-major offset = 6*21+5. Multiply by four for bytes. matrix size in bytes = 588.

### 20. B

Each block allocates 9 warps with 30 idle slots in its last warp. Blocks cannot share warps. idle slots across the grid = 150.

### 21. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['H->X']. immediate dominator of N = X, immediate postdominator of F = H nodes with two outgoing edges = 4.

### 22. C

The array is private to one thread. Each copy occupies 76 bytes, so 192 copies occupy 14592 bytes. total private array elements allocated = 3648.

### 23. A

Grid = 62 by 12. Launched = 47616; valid = 44988. Bottom-right block covers 1 by 4. blocks launched = 744.

### 24. D

Grid = 93 by 2. Launched = 23808; valid = 16974. Bottom-right block covers 2 by 7. blocks launched = 186.

### 25. A

Count unique floor((9+1*lane)/8) values. The 1 sectors contain 32 bytes for 24 useful bytes. byte offset of final active lane = 56.

### 26. D

Block limits from slots, threads, registers and shared memory are [16, 8, 14, 3]. Minimum 3 gives 576 resident threads. registers allocated per block = 4608.

### 27. B

A, B and C partition lanes into [0,12), [12,31), [31,32). D excludes the first 8. calls to A = 12.

### 28. ABC

Row-major offset = 2*4+1; column-major offset = 1*6+2. Multiply by four for bytes. row-major element offset = 9; row-major byte offset = 36; column-major element offset = 8; matrix size in bytes = 96.

### 29. BD

264 outputs each use 15 products and 14 additions. scalar multiplies = 3960; scalar additions = 3696; entries in matrix A = 360; output elements = 264.

### 30. ABCD

52 global loads replace 416 reads. There are 4 load barriers and 3 reuse barriers. barrier phases = 7; global reads saved vs uncached direct reads = 364; shared word reads = 416; global word loads = 52.

### 31. B

Rank = 12*13+9 = 165. Divide by 32 for warp index and take remainder for lane. warp index = 5.

### 32. D

The source is device storage and the destination is host storage.

### 33. B

64 global loads replace 512 reads. There are 8 load barriers and 7 reuse barriers. shared word reads = 512.

### 34. D

Slide the three weights across successive windows. Weighted sums are [126, 140, 133]. output at index 1 = 140.

### 35. A

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['F->T']. immediate dominator of M = T, immediate postdominator of A = Z nodes with two outgoing edges = 4.

### 36. D

Bank indices repeat every 32/gcd(11,32)=32 lanes. Thus 27 banks serve 27 requests in 1 rounds. unused banks = 5.

### 37. D

Useful slots = 32*11+25*24+7*16 = 1064; issued instructions = 51. warp instructions issued = 51.

### 38. C

Each period of 5 selects 2 lanes for f. Counts by warp are [14, 12, 13]. threads calling g = 57.

### 39. A

The block index identifies the enclosing block.

### 40. BC

Rank = 10*11+5 = 115. Divide by 32 for warp index and take remainder for lane. linear thread rank = 115; lane ID = 19; warps allocated to the block = 5; warp index = 3.

### 41. ACD

240 global loads replace 2160 reads. There are 16 load barriers and 15 reuse barriers. barrier phases = 31, global word loads = 240, global reads saved vs uncached direct reads = 1920, shared word reads = 2160.

### 42. B

Grid = 76 by 6. Launched = 29184; valid = 28341. Bottom-right block covers 3 by 7. blocks launched = 456.

### 43. D

Net growth per split is 3-1=2. Peak = 14; final depth = 13. new entries pushed before pops, counting all insertions = 9.

### 44. B

Count unique floor((10+5*lane)/8) values. The 3 sectors contain 96 bytes for 20 useful bytes. byte offset of final active lane = 120.

### 45. C

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['H->X', 'N->E']. immediate dominator of H = E, immediate postdominator of K = E nodes with two outgoing edges = 3.

### 46. BCD

5*25=125 threads need ceil(125/32)=4 warps. warps after packing = 4, unused slots after packing = 3, warp issues saved per instruction = 1, active threads after regrouping = 125.

### 47. ABCD

There are 60 rows at 72 bytes each. Padding alone adds 240 bytes. bytes for all arrays = 4320; unpadded bytes across all arrays = 4080; padding bytes in total = 240; row stride in bytes = 72.

### 48. A

Net growth per split is 3-1=2. Peak = 46; final depth = 43. new entries pushed before pops, counting all insertions = 33.

### 49. A

Local memory has thread scope.

### 50. A

Bank indices repeat every 32/gcd(19,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. unused banks = 0.
