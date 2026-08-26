# Find All Divisors of a Number

A Python program that finds all divisors of a given positive integer using an optimized square-root approach.

Instead of checking every number from `1` to `N`, the algorithm only searches up to `√N`. Whenever a divisor is found, its corresponding factor is obtained at the same time.

## Example

For:

```text
N = 40
```

The divisors are:

```text
1 2 4 5 8 10 20 40
```

## Approach

The key observation is that divisors occur in pairs.

For example, for `40`:

```text
1 × 40
2 × 20
4 × 10
5 × 8
```

Once the search reaches `√40`, every remaining divisor has already been found through its corresponding pair.

The program therefore uses:

```python
math.isqrt(N)
```

to determine the integer square root and limits the search accordingly.

## Implementation

```python
import math

class Solution:
    def getDivisors(self, N):
        res = []

        for i in range(1, int(math.isqrt(N)) + 1):
            if N % i == 0:
                res.append(i)

                if i != N // i:
                    res.append(N // i)

        return res


sol = Solution()

N = 40

result = sol.getDivisors(N)

print("Divisors of", N, ":", *result)
```

## How It Works

For every value of `i` from `1` through `√N`, the program checks:

```python
N % i == 0
```

If the remainder is zero, `i` is a divisor.

Its paired divisor can then be calculated as:

```python
N // i
```

For `N = 40`:

```text
i = 1 → 40
i = 2 → 20
i = 4 → 10
i = 5 → 8
```

So the pairs are:

```text
(1, 40)
(2, 20)
(4, 10)
(5, 8)
```

Together they produce all divisors.

## Why Check Only Up to √N?

Suppose:

```text
N = 40
```

Its square root is approximately:

```text
√40 ≈ 6.32
```

After checking values up to `6`, no new divisor pairs can begin.

Every divisor greater than `√N` has a corresponding divisor smaller than `√N`.

This reduces unnecessary iterations compared with checking every number up to `N`.

## Handling Perfect Squares

There is one important condition:

```python
if i != N // i:
```

This prevents a perfect square from adding the same divisor twice.

For example:

```text
N = 36

6 × 6 = 36
```

Without the condition, `6` would be appended twice.

The condition ensures that the divisor appears only once.

## Example

### Input

```text
N = 36
```

### Divisor Pairs

```text
1 × 36
2 × 18
3 × 12
4 × 9
6 × 6
```

### Output

```text
1 36 2 18 3 12 4 9 6
```

The exact order depends on when each divisor pair is appended.

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time Complexity | `O(√N)` |
| Auxiliary Space | `O(k)` |

Here, `k` represents the number of divisors stored in the result list.

The loop performs at most `√N` iterations, which is significantly smaller than `N` for large inputs.

## Concepts Covered

- Classes and methods
- Lists
- `math.isqrt()`
- Modulo operator `%`
- Integer division `//`
- Divisor pairs
- Square-root optimization
- Perfect-square handling

## Key Takeaway

The main optimization is the divisor-pair relationship:

```text
If i divides N,
then N / i is also a divisor.
```

Searching only up to `√N` is enough to discover every pair.
