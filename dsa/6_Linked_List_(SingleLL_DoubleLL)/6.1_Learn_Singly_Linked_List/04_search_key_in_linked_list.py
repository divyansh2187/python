# ============================================================
# DSA NOTES: SEARCH A KEY IN A SINGLY LINKED LIST
# ============================================================
#
# PROBLEM:
# Given the head of a singly linked list and an integer key,
# determine whether the key exists in the linked list.
#
# Return True if the key is found; otherwise return False.
#
# EXAMPLE:
#
# Linked list: 10 -> 20 -> 30 -> 40 -> None
# key = 30
# Output: True
#
# Linked list: 10 -> 20 -> 30 -> 40 -> None
# key = 50
# Output: False
#
# ------------------------------------------------------------
# APPROACH: LINEAR SEARCH / TRAVERSAL
# ------------------------------------------------------------
#
# 1. If head is None, the linked list is empty. Return False.
# 2. Create a temporary pointer curr and initialize it to head.
# 3. Traverse while curr is not None.
# 4. At each node, compare curr.data with key.
# 5. If they are equal, return True immediately.
# 6. Otherwise, move to the next node using curr = curr.next.
# 7. If traversal finishes, the key was not found. Return False.
#
# ------------------------------------------------------------
# DRY RUN: KEY IS PRESENT
# ------------------------------------------------------------
#
# List: 10 -> 20 -> 30 -> 40 -> None
# key = 30
#
# Start:
#   curr points to node 10.
#
# Check 1:
#   curr.data = 10
#   10 == 30 is False
#   Move curr to node 20.
#
# Check 2:
#   curr.data = 20
#   20 == 30 is False
#   Move curr to node 30.
#
# Check 3:
#   curr.data = 30
#   30 == 30 is True
#   Return True.
#
# ------------------------------------------------------------
# DRY RUN: KEY IS NOT PRESENT
# ------------------------------------------------------------
#
# List: 10 -> 20 -> 30 -> None
# key = 50
#
# Check 10: not equal, move to 20.
# Check 20: not equal, move to 30.
# Check 30: not equal, move to None.
# curr is now None, so the loop stops.
# Return False.
#
# ------------------------------------------------------------
# CORRECT PYTHON IMPLEMENTATION
# ------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Solution:
    def searchKey(self, head, key):
        if head is None:
            return False

        curr = head

        while curr is not None:
            if curr.data == key:
                return True

            curr = curr.next

        return False


# ------------------------------------------------------------
# COMPLEXITY ANALYSIS
# ------------------------------------------------------------
#
# Time Complexity:
#   Best case: O(1), when the key is at the head.
#   Worst case: O(n), when the key is at the end or absent.
#
# Auxiliary Space Complexity:
#   O(1), because only one temporary pointer is used.
#
# ------------------------------------------------------------
# COMMON MISTAKES TO AVOID
# ------------------------------------------------------------
#
# 1. Do not forget to move curr:
#       curr = curr.next
#    Without this line, the loop can run forever.
#
# 2. Do not return False immediately after checking the first
#    node. Continue traversing if the key does not match.
#
# 3. Return False only after the traversal is complete.
#
# 4. Handle an empty linked list before accessing head.data.
#
# 5. Use curr.data to compare the node's stored value with key.
#
# ------------------------------------------------------------
# INTERVIEW EXPLANATION
# ------------------------------------------------------------
#
# "I use a temporary pointer starting at the head and traverse
# the linked list. At each node, I compare its data with the
# target key. If they match, I return True. If I reach the end
# without finding the key, I return False. This takes O(n)
# time in the worst case and O(1) auxiliary space."
#
# ------------------------------------------------------------
# QUICK REVISION CHECKLIST
# ------------------------------------------------------------
#
# [ ] Handle head is None.
# [ ] Initialize curr = head.
# [ ] Traverse while curr is not None.
# [ ] Compare curr.data with key.
# [ ] Return True when found.
# [ ] Move curr to curr.next.
# [ ] Return False after the loop.
#
# MEMORY TRICK:
# Check current node -> move next -> stop at None.
#
# ------------------------------------------------------------
# PRACTICE PROBLEM LINK
# ------------------------------------------------------------
#
# GeeksforGeeks: Search in Linked List
# https://www.geeksforgeeks.org/problems/search-in-linked-list-1664434326/1
#
# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------

def build_linked_list(values):
    if not values:
        return None

    head = Node(values[0])
    curr = head

    for value in values[1:]:
        curr.next = Node(value)
        curr = curr.next

    return head


def run_tests():
    solution = Solution()

    # Key found at the head.
    head = build_linked_list([10, 20, 30])
    assert solution.searchKey(head, 10) is True

    # Key found in the middle.
    head = build_linked_list([10, 20, 30])
    assert solution.searchKey(head, 20) is True

    # Key found at the last node.
    head = build_linked_list([10, 20, 30])
    assert solution.searchKey(head, 30) is True

    # Key is absent.
    head = build_linked_list([10, 20, 30])
    assert solution.searchKey(head, 40) is False

    # Empty linked list.
    assert solution.searchKey(None, 10) is False

    # Single-node list: key found.
    head = build_linked_list([7])
    assert solution.searchKey(head, 7) is True

    # Single-node list: key absent.
    head = build_linked_list([7])
    assert solution.searchKey(head, 8) is False

    # Negative key.
    head = build_linked_list([-5, 0, 5])
    assert solution.searchKey(head, -5) is True

    print("All 8 test cases passed.")


if __name__ == "__main__":
    run_tests()
