# Passwords in Plain Sight - Challenge 1

## Left Right Difference

### Problem
Given a 0-indexed integer array `nums`, find a 0-indexed integer array `answer` where:
- `answer[i] = |leftSum[i] - rightSum[i]|`
- `leftSum[i]` is the sum of elements to the **left** of index `i`
- `rightSum[i]` is the sum of elements to the **right** of index `i`

### Solution Approach

Uses a **running sum trick** — iterates once while maintaining both left and right sums on the fly.

- **Time Complexity**: O(n)
- **Space Complexity**: O(n) for the output array

### Example

```
Input:  nums = [10, 4, 8, 3]
Output: [15, 1, 11, 22]
```
