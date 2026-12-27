# Third-party notices

## UCAS-GPU-Study-Flow

The following files are adapted from [Wzhongkai/UCAS-GPU-Study-Flow at b790246](https://github.com/Wzhongkai/UCAS-GPU-Study-Flow/tree/b790246f0941478d275ea3491ce6ea77ac0e525c).

- `gpupt/course_checks.py` contains the bounded GPU exercise solvers from [src/course_checks.py](https://github.com/Wzhongkai/UCAS-GPU-Study-Flow/blob/b790246f0941478d275ea3491ce6ea77ac0e525c/src/course_checks.py) and their GPU-specific fallback checks from [src/course_reasoning.py](https://github.com/Wzhongkai/UCAS-GPU-Study-Flow/blob/b790246f0941478d275ea3491ce6ea77ac0e525c/src/course_reasoning.py). The latter are inlined, with semester date lookup omitted.
- `gpupt/course_parser.py` contains `parse` and its regular expressions from [src/search.py](https://github.com/Wzhongkai/UCAS-GPU-Study-Flow/blob/b790246f0941478d275ea3491ce6ea77ac0e525c/src/search.py). Only the imports used by this parser are included.

The Python code has been reformatted. The [upstream license](https://github.com/Wzhongkai/UCAS-GPU-Study-Flow/blob/b790246f0941478d275ea3491ce6ea77ac0e525c/LICENSE) applies to both files.

```text
MIT License

Copyright (c) 2026 Wzhongkai

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
