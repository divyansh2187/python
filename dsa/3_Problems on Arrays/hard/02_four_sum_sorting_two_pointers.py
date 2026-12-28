"""
36. 4Sum — Sorting + Two Pointers
Problem: LeetCode 18
https://leetcode.com/problems/4sum/

Problem:
Return all unique quadruplets [a, b, c, d] whose sum equals target.
Each quadruplet must use four different indices.

Approach:
1. Sort the array.
2. Fix the first value with i.
3. Fix the second value with j.
4. Search for the remaining pair using k and l.
5. If total > target, move l left to reduce the sum.
6. If total < target, move k right to increase the sum.
7. If total == target, save the quadruplet and move both pointers.
8. Skip duplicate values at all four positions.

IMPORTANT FIX FROM YOUR CODE:
After l -= 1, compare arr[l] with arr[l + 1], not arr[i + 1].
arr[l + 1] is the value that the right pointer just moved away from.

Complexity:
Sorting: O(n log n)
Search: O(n^3)
Overall time: O(n^3)
Auxiliary space: O(1), excluding sorting details and output.

Duplicate conditions:
i: if i > 0 and arr[i] == arr[i - 1]: continue
j: if j > i + 1 and arr[j] == arr[j - 1]: continue
k: after k += 1, skip arr[k] == arr[k - 1]
l: after l -= 1, skip arr[l] == arr[l + 1]

Why j > i + 1?
The first j position is always allowed, even if arr[j] equals arr[i].
Only later j positions are checked against their previous value.

Dry run:
Input:  [1, 0, -1, 0, -2, 2], target = 0
Sorted: [-2, -1, 0, 0, 1, 2]
Output:
[[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]

Interview explanation:
"I sort the input, fix the first two values with nested loops, and use two
pointers to find the remaining pair. Since the array is sorted, I move the
right pointer left when the sum is too large and the left pointer right
when the sum is too small. I skip duplicate values at all four positions.
The time complexity is O(n^3)."

Common questions:
1. Why sort? It enables directional pointer movement and duplicate skipping.
2. Why move l when total > target? A smaller right value reduces the sum.
3. Why move k when total < target? A larger left value increases the sum.
4. Why move both pointers after a match? To search for another pair.
5. Why compare arr[l] with arr[l + 1]? It is the previous right-pointer value.

Edge cases:
[] with target 0 -> []
[0, 0, 0, 0] with target 0 -> [[0, 0, 0, 0]]
[2, 2, 2, 2, 2] with target 8 -> [[2, 2, 2, 2]]
[1, 2, 3, 4] with target 100 -> []


"""

class Solution:
    def fourSum(self, arr: list[int], target: int) -> list[list[int]]:
        n = len(arr)
        arr.sort()
        result = []

        for i in range(n):
            if i > 0 and arr[i] == arr[i - 1]:
                continue

            for j in range(i + 1, n):
                if j > i + 1 and arr[j] == arr[j - 1]:
                    continue

                k = j + 1
                l = n - 1

                while k < l:
                    total = arr[i] + arr[j] + arr[k] + arr[l]

                    if total == target:
                        result.append([arr[i], arr[j], arr[k], arr[l]])
                        k += 1
                        l -= 1

                        while k < l and arr[k] == arr[k - 1]:
                            k += 1

                        while k < l and arr[l] == arr[l + 1]:
                            l -= 1

                    elif total > target:
                        l -= 1
                    else:
                        k += 1

        return result


def normalize(result):
    return {tuple(item) for item in result}


def run_tests():
    solution = Solution()
    tests = [
        ([1, 0, -1, 0, -2, 2], 0,
         {(-2, -1, 1, 2), (-2, 0, 0, 2), (-1, 0, 0, 1)}),
        ([2, 2, 2, 2, 2], 8, {(2, 2, 2, 2)}),
        ([0, 0, 0, 0], 0, {(0, 0, 0, 0)}),
        ([], 0, set()),
        ([1, 2, 3, 4], 10, {(1, 2, 3, 4)}),
        ([1, 2, 3, 4], 100, set()),
        ([-3, -1, 0, 2, 4, 5], 2, {(-3, -1, 2, 4)}),
        ([0, 0, 0, 0, 0, 0], 0, {(0, 0, 0, 0)}),
    ]

    for arr, target, expected in tests:
        actual = normalize(solution.fourSum(arr.copy(), target))
        assert actual == expected, (arr, target, expected, actual)

    print(f"All {len(tests)} test cases passed.")


if __name__ == "__main__":
    run_tests()


# Revision checklist:
# [ ] Sort the array.
# [ ] Skip duplicate i and j values.
# [ ] Set k = j + 1 and l = n - 1.
# [ ] Move l left when total > target.
# [ ] Move k right when total < target.
# [ ] Move both after a match.
# [ ] Skip duplicate k and l values.

# The code below is the corrected version of your approach.