# Practice 09 · Answer key

### 1. A

Grid = 58 by 16. Launched = 59392; valid = 59008. Bottom-right block covers 10 by 4. threads launched = 59392.

### 2. D

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of N = X, immediate postdominator of W = G immediate dominator of N = X.

### 3. AD

18*8=144 threads need ceil(144/32)=5 warps. warp issues saved per instruction = 13; warps after packing = 5; active threads after regrouping = 144; unused slots after packing = 16.

### 4. A

There are 156 rows at 72 bytes each. Padding alone adds 624 bytes. bytes for all arrays = 11232.

### 5. CD

Grid = 10 by 27. Launched = 17280; valid = 15729. Bottom-right block covers 3 by 3. unused threads = 1551, valid threads in the bottom-right block = 9, blocks launched = 270, threads launched = 17280, threads in the bottom-right block that skip work = 55.

### 6. A

66 global loads replace 132 reads. There are 6 load barriers and 5 reuse barriers. barrier phases = 11.

### 7. ABD

Bank indices repeat every 32/gcd(9,32)=32 lanes. Thus 23 banks serve 23 requests in 1 rounds. banks used = 23, service rounds = 1, last lane bank ID = 17, unused banks = 9.

### 8. D

A, B and C partition lanes into [0,12), [12,31), [31,32). D excludes the first 1. calls to B = 19.

### 9. A

Useful slots = 32*3+25*8+7*14 = 394; issued instructions = 25. useful lane-instructions = 394.

### 10. A

Each period of 2 selects 1 lanes for f. Counts by warp are [16, 16, 16, 16, 16]. threads calling f in the last warp = 16.

### 11. C

Slide the three weights across successive windows. Weighted sums are [163, 162, 114]. output at index 2 = 114.

### 12. AB

The staged shape is 42 by 36. Subtract 352 interior elements to isolate the halo. halo elements = 1160; input bytes = 6048; staged input width = 42; staged elements = 1512.

### 13. B

14*25=350 threads need ceil(350/32)=11 warps. warps after packing = 11.

### 14. C

Bank indices repeat every 32/gcd(15,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. banks used = 32.

### 15. A

216 global loads replace 648 reads. There are 18 load barriers and 17 reuse barriers. barrier phases = 35.

### 16. B

Each slice has 224 elements. Multiply by core ID for the starting index, or by 2 for slice bytes. element offset for core 7 = 1568.

### 17. C

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['L->F']. immediate dominator of F = A, immediate postdominator of A = F immediate dominator of F = A.

### 18. B

Count unique floor((7+6*lane)/8) values. The 9 sectors contain 288 bytes for 44 useful bytes. distinct sectors = 9.

### 19. ABCD

Rank = 1*6+5 = 11. Divide by 32 for warp index and take remainder for lane. linear thread rank = 11; warps allocated to the block = 3; warp index = 0; lane ID = 11.

### 20. C

Row-major offset = 4*11+2; column-major offset = 2*9+4. Multiply by four for bytes. row-major element offset = 46.

### 21. D

Slide the three weights across successive windows. Weighted sums are [75, 122, 83]. output at index 2 = 83.

### 22. B

Grid = 17 by 27. Launched = 58752; valid = 56175. Bottom-right block covers 13 by 3. threads launched = 58752.

### 23. D

Bank indices repeat every 32/gcd(47,32)=32 lanes. Thus 16 banks serve 16 requests in 1 rounds. banks used = 16.

### 24. ABCD

Rank = 1*25+6 = 31. Divide by 32 for warp index and take remainder for lane. lane ID = 31; linear thread rank = 31; warps allocated to the block = 7; warp index = 0.

### 25. D

Each period of 5 selects 2 lanes for f. Counts by warp are [14, 12]. threads calling f in the last warp = 12.

### 26. A

Count unique floor((10+9*lane)/8) values. The 6 sectors contain 192 bytes for 24 useful bytes. distinct sectors = 6.

### 27. B

Pointer offsets are in elements. Multiply offsets and count by 8 to obtain bytes. Source is h. cudaMemcpy byte count = 3880.

### 28. ABD

Net growth per split is 3-1=2. Peak = 19; final depth = 17. peak depth = 19, final depth = 17, net increase from start to finish = 8, new entries pushed before pops, counting all insertions = 15.

### 29. C

Grid = 32 by 10. Launched = 81920; valid = 73370. Bottom-right block covers 10 by 1. threads launched = 81920.

### 30. C

Row-major offset = 6*10+3; column-major offset = 3*8+6. Multiply by four for bytes. row-major element offset = 63.

### 31. BC

Block limits from slots, threads, registers and shared memory are [16, 8, 16, 2]. Minimum 2 gives 512 resident threads. occupancy in percent rounded down = 25; registers allocated per block = 4096; resident blocks = 2; resident warps = 16.

### 32. C

True lanes are [12, 20, 28]; combine their bit weights. The active count is 25. true-path mask as an unsigned integer = 269488128.

### 33. D

Each slice has 384 elements. Multiply by core ID for the starting index, or by 2 for slice bytes. element offset for core 6 = 2304.

### 34. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: []. immediate dominator of N = U, immediate postdominator of N = E immediate dominator of N = U.

### 35. D

Count unique floor((16+5*lane)/8) values. The 2 sectors contain 64 bytes for 12 useful bytes. distinct sectors = 2.

### 36. ABCD

Net growth per split is 3-1=2. Peak = 33; final depth = 26. final depth = 26; net increase from start to finish = 15; peak depth = 33; new entries pushed before pops, counting all insertions = 33.

### 37. B

Each block allocates 20 warps with 21 idle slots in its last warp. Blocks cannot share warps. fully populated warps across the grid = 76.

### 38. A

Bank indices repeat every 32/gcd(39,32)=32 lanes. Thus 32 banks serve 32 requests in 1 rounds. banks used = 32.

### 39. B

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['Z->V']. immediate dominator of Z = P, immediate postdominator of P = Z immediate dominator of Z = P.

### 40. AB

Net growth per split is 3-1=2. Peak = 29; final depth = 16. peak depth = 29; net increase from start to finish = 13; new entries pushed before pops, counting all insertions = 39; final depth = 16.

### 41. AB

A, B and C partition lanes into [0,11), [11,27), [27,32). D excludes the first 4. calls to B = 16, calls to C = 5, calls to D = 28, calls to A = 11.

### 42. A

The array is private to one thread. Each copy occupies 36 bytes, so 96 copies occupy 3456 bytes. combined array bytes = 3456.

### 43. BD

Intersect predecessor dominator sets; reverse edges for postdominance. Back edges: ['D->X']. immediate dominator of G = U, immediate postdominator of G = X immediate dominator of G = U, immediate postdominator of G = X, back edges (target dominates source) = 1, nodes with two outgoing edges = 2.

### 44. A

80 outputs each use 17 products and 16 additions. scalar multiplies = 1360.

### 45. C

Grid = 120 by 39. Launched = 149760; valid = 148180. Bottom-right block covers 4 by 3. threads launched = 149760.

### 46. B

Block limits from slots, threads, registers and shared memory are [16, 16, 14, 18]. Minimum 14 gives 1344 resident threads. resident blocks = 14.

### 47. BCD

Bank indices repeat every 32/gcd(34,32)=16 lanes. Thus 15 banks serve 15 requests in 1 rounds. last lane bank ID = 10; unused banks = 17; banks used = 15; service rounds = 1.

### 48. ABCD

Pointer offsets are in elements. Multiply offsets and count by 8 to obtain bytes. Source is d. elements in the interval being copied = 380; source byte offset = 48; cudaMemcpy byte count = 3040; destination byte offset = 32.

### 49. B

The array is private to one thread. Each copy occupies 56 bytes, so 128 copies occupy 7168 bytes. combined array bytes = 7168.

### 50. B

Each block allocates 12 warps with 12 idle slots in its last warp. Blocks cannot share warps. fully populated warps across the grid = 88.
