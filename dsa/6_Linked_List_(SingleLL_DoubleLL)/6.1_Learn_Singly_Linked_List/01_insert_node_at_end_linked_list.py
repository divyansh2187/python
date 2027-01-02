# ============================================================
# DSA NOTES: INSERT A NODE AT THE END OF A SINGLY LINKED LIST
# ============================================================
#
# PROBLEM:
# Insert a new node containing x at the end of a singly linked
# list. Return the head of the updated linked list.
#
# EXAMPLE:
# Before: 10 -> 20 -> 30 -> None
# Insert: 40
# After:  10 -> 20 -> 30 -> 40 -> None
#
# ------------------------------------------------------------
# APPROACH: TRAVERSAL
# ------------------------------------------------------------
#
# 1. Create a new node containing x.
# 2. If head is None, the list is empty. Return the new node.
# 3. Otherwise, start a temporary pointer at head.
# 4. Move it until it reaches the last node.
# 5. Connect the last node to the new node.
# 6. Return the original head.
#
# WHY use "while curr.next is not None"?
# We must stop ON the last node so that we can update its next
# pointer. If we loop while curr is not None, curr moves past
# the last node and becomes None.
#
# ------------------------------------------------------------
# DRY RUN
# ------------------------------------------------------------
#
# Initial list: 10 -> 20 -> 30 -> None
# x = 40
#
# newnode = Node(40)
# curr starts at node 10.
#
# Check curr.next:
#   curr is 10, next is 20 -> move to 20.
#   curr is 20, next is 30 -> move to 30.
#   curr is 30, next is None -> stop.
#
# Connect:
#   curr.next = newnode
#
# Result:
#   10 -> 20 -> 30 -> 40 -> None
#
# EMPTY LIST:
#   head = None
#   Return Node(40) directly.
#   Result: 40 -> None
#
# ------------------------------------------------------------
# CORRECT IMPLEMENTATION
# ------------------------------------------------------------

class Node:
    def __init__(self, data: int) -> None:
        self.data = data
        self.next = None


class Solution:
    def insertAtEnd(self, head: "Node | None", x: int) -> "Node":
        newnode = Node(x)

        if head is None:
            return newnode

        curr = head

        while curr.next is not None:
            curr = curr.next

        curr.next = newnode

        return head


# ------------------------------------------------------------
# COMPLEXITY
# ------------------------------------------------------------
#
# Time: O(n) - in the worst case, traverse all n nodes.
# Auxiliary space: O(1) - only a constant number of pointers.
#
# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------
#
# 1. Do not use self.head. The function receives head as input.
# 2. Do not loop with "while curr is not None"; stop at the
#    last node using "while curr.next is not None".
# 3. Do not forget curr.next = newnode.
# 4. Do not forget to return head for a non-empty list.
# 5. For an empty list, return the new node as the new head.
#
# ------------------------------------------------------------
# INTERVIEW EXPLANATION
# ------------------------------------------------------------
#
# "I create a new node with the given value. If the list is
# empty, I return this node as the head. Otherwise, I traverse
# to the last node, connect its next pointer to the new node,
# and return the original head."
#
# ------------------------------------------------------------
# QUICK REVISION
# ------------------------------------------------------------
#
# [ ] Create new node.
# [ ] Handle empty list.
# [ ] Set curr = head.
# [ ] Traverse to the last node.
# [ ] Link curr.next to newnode.
# [ ] Return head.
#
# Memory trick:
# Stop at last node -> connect new node -> return head.
#
# ------------------------------------------------------------
# PRACTICE PROBLEM LINK
# ------------------------------------------------------------
# GeeksforGeeks: Insert a Node at the End of a Linked List
# https://www.geeksforgeeks.org/problems/insert-a-node-at-the-end-of-a-linked-list/1
# ------------------------------------------------------------
#
# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------

def linked_list_to_list(head):
    values = []
    curr = head
    while curr is not None:
        values.append(curr.data)
        curr = curr.next
    return values


def run_tests():
    solution = Solution()

    # Empty list.
    head = solution.insertAtEnd(None, 40)
    assert linked_list_to_list(head) == [40]

    # One-node list.
    head = Node(10)
    head = solution.insertAtEnd(head, 20)
    assert linked_list_to_list(head) == [10, 20]

    # Multiple nodes.
    head = Node(10)
    head.next = Node(20)
    head.next.next = Node(30)
    head = solution.insertAtEnd(head, 40)
    assert linked_list_to_list(head) == [10, 20, 30, 40]

    # Negative value.
    head = Node(5)
    head = solution.insertAtEnd(head, -2)
    assert linked_list_to_list(head) == [5, -2]

    # Zero value.
    head = Node(1)
    head = solution.insertAtEnd(head, 0)
    assert linked_list_to_list(head) == [1, 0]

    print("All 5 test cases passed.")


if __name__ == "__main__":
    run_tests()
