"""
====================================================
          DSA NOTES - ARRAY MINIMUM & MAXIMUM
====================================================

QUESTION:
Find the smallest and largest element in an array.

EXAMPLE:
arr = [3, 5, 1, 9, 2]

OUTPUT:
Minimum = 1
Maximum = 9


              REMEMBER THE 5 STEPS
----------------------------------------------------
1. INITIALIZE  -> Assume first element is both.
2. TRAVERSE    -> Visit every array element.
3. COMPARE     -> Is current element smaller?
4. UPDATE      -> Is current element larger?
5. RETURN      -> Give minimum and maximum.
====================================================
"""


class Solution:
    def getMinMax(self, arr):
        # STEP 1: START WITH FIRST ELEMENT
        minimum = arr[0]
        maximum = arr[0]

        # STEP 2: CHECK EVERY ELEMENT
        for i in range(len(arr)):

            # STEP 3: FIND SMALLEST
            if arr[i] < minimum:
                minimum = arr[i]

            # STEP 4: FIND LARGEST
            if arr[i] > maximum:
                maximum = arr[i]

        # STEP 5: RETURN ANSWER
        return minimum, maximum


# ==================================================
#                    DRY RUN
# ==================================================

arr = [3, 5, 1, 9, 2]

obj = Solution()
minimum, maximum = obj.getMinMax(arr)

print("Array   :", arr)
print("Minimum :", minimum)
print("Maximum :", maximum)


# ==================================================
#                COMPLEXITY ANALYSIS
# ==================================================
# Time Complexity  : O(n)  -> One traversal
# Space Complexity : O(1)  -> Two variables


# ==================================================
#                  MEMORY TRICK
# ==================================================
# MINIMUM = CURRENT < MINIMUM
# MAXIMUM = CURRENT > MAXIMUM
#
# Initialize -> Loop -> Compare -> Update -> Return
# ==================================================


# ==================================================
#             PRACTICE WITHOUT LOOKING
# ==================================================
# 1. [10, 20, 5, 40, 2]
# 2. [-10, -5, -20, -1]
# 3. [100, 50, 25, 75]
#
# Try writing the solution from memory before
# checking the code above.
# ==================================================




# ==================================================
#                  PRACTICE LINK
# ==================================================
# GeeksforGeeks:
# https://www.geeksforgeeks.org/problems/find-minimum-and-maximum-element-in-an-array4428/1
#
# Goal: Solve this problem without looking at notes.
# ==================================================