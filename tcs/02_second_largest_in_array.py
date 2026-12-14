"""
====================================================
          DSA #02 - SECOND LARGEST IN ARRAY
====================================================

QUESTION:
Find the second-largest DISTINCT element in an array.

EXAMPLE:
arr = [12, 35, 1, 10, 34, 1]

OUTPUT:
Second Largest = 34

REMEMBER THE 5 STEPS
----------------------------------------------------
1. INITIALIZE -> largest and second placeholders.
2. TRAVERSE   -> Visit every element once.
3. COMPARE    -> Is the current number the new largest?
4. UPDATE     -> Shift largest, or update second.
5. RETURN     -> Return second, or -1 if it doesn't exist.
====================================================

IMPORTANT:
Second largest means SECOND-LARGEST DISTINCT value.
Duplicate maximum values do not count.
"""


class Solution:
    def getSecondLargest(self, arr: list[int]) -> int:

        # STEP 1: INITIALIZE
        NEG_INF = float("-inf")
        largest = NEG_INF
        second = NEG_INF

        # STEP 2: TRAVERSE EVERY ELEMENT
        for num in arr:

            # STEP 3: FOUND A NEW LARGEST
            if num > largest:
                second = largest
                largest = num

            # STEP 4: FOUND A NEW SECOND LARGEST
            elif num > second and num < largest:
                second = num

        # STEP 5: CHECK WHETHER SECOND LARGEST EXISTS
        if second == NEG_INF:
            return -1

        return second


# ==================================================
#                    DRY RUN
# ==================================================

arr = [12, 35, 1, 10, 34, 1]

obj = Solution()
answer = obj.getSecondLargest(arr)

print("Array          :", arr)
print("Second Largest :", answer)


# Dry-run table:
#
# Current number | Largest | Second
# ---------------|---------|-------
# Initial        | -inf    | -inf
# 12             | 12      | -inf
# 35             | 35      | 12
# 1              | 35      | 12
# 10             | 35      | 12
# 34             | 35      | 34
# 1              | 35      | 34
#
# Final answer = 34


# ==================================================
#               COMPLEXITY ANALYSIS
# ==================================================
# Time Complexity  : O(n) -> One traversal.
# Space Complexity : O(1) -> Two variables.
# ==================================================


# ==================================================
#                  MEMORY TRICK
# ==================================================
# IF current > largest:
#     second = largest
#     largest = current
#
# ELIF current > second AND current < largest:
#     second = current
#
# IF second is still -inf:
#     return -1
#
# Initialize -> Traverse -> Compare -> Update -> Return
# ==================================================


# ==================================================
#             PRACTICE WITHOUT LOOKING
# ==================================================
# 1. [10, 20, 5, 8]       -> 10
# 2. [5, 5, 4, 3]         -> 4
# 3. [-10, -5, -20, -1]   -> -5
# 4. [100, 100, 100]      -> -1
# 5. [7, 7, 9, 9, 8]      -> 8
#
# Write the function from memory before checking.
# ==================================================


# ==================================================
#                   PRACTICE LINK
# ==================================================
# GeeksforGeeks:
# https://www.geeksforgeeks.org/problems/second-largest3735/1
# ==================================================
