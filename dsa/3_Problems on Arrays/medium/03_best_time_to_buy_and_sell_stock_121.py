"""
Problem 04: Best Time to Buy and Sell Stock (LeetCode 121)
Pattern: Greedy / Array Traversal

PROBLEM STATEMENT
-----------------
Given prices[i], the stock price on day i, choose one day to buy and a
later day to sell. Return the maximum possible profit. If no profit is
possible, return 0. The buy day must be before the sell day.

EXAMPLES
--------
[7, 1, 5, 3, 6, 4] -> 5 (buy at 1, sell at 6)
[7, 6, 4, 3, 1]   -> 0 (no profitable transaction)
[2, 4, 1]         -> 2 (buy at 2, sell at 4)

APPROACH
--------
Maintain two variables:
- minimum_price: lowest price seen so far.
- maximum_profit: best profit found so far.

For each later day:
1. Calculate profit if selling today: prices[i] - minimum_price.
2. Update maximum_profit.
3. Update minimum_price if today's price is lower.

WHY IT WORKS
------------
For a sale on the current day, the lowest earlier price gives the
largest possible profit. Checking each day against the minimum price
seen so far considers the best transaction ending on that day. Taking
the maximum over all days gives the answer.

OPTIMAL SOLUTION
----------------
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minimum_price = prices[0]
        maximum_profit = 0

        for i in range(1, len(prices)):
            maximum_profit = max(
                maximum_profit,
                prices[i] - minimum_price
            )
            minimum_price = min(minimum_price, prices[i])

        return maximum_profit


"""
DRY RUN
-------
prices = [7, 1, 5, 3, 6, 4]

Initial: minimum_price = 7, maximum_profit = 0

Price | Profit today | Maximum profit | Minimum price after update
------|--------------|----------------|---------------------------
1     | 1 - 7 = -6   | 0              | 1
5     | 5 - 1 = 4    | 4              | 1
3     | 3 - 1 = 2    | 4              | 1
6     | 6 - 1 = 5    | 5              | 1
4     | 4 - 1 = 3    | 5              | 1

Answer: 5 (buy at 1, sell at 6).

COMPLEXITY ANALYSIS
-------------------
Time: O(n) - one traversal.
Space: O(1) - only two variables.

INTERVIEW EXPLANATION
--------------------
"I traverse the prices once while tracking the minimum price seen so
far. For each day, I calculate the profit from selling that day and
update the maximum profit. Then I update the minimum price if today's
price is lower. This ensures buying happens before selling and takes
O(n) time with O(1) extra space."

COMMON FOLLOW-UP QUESTIONS
---------------------------
1. Why calculate profit before updating minimum_price?
   The buy day must be earlier than the sell day. This order prevents
   using the same day to buy and sell.

2. What if prices continuously decrease?
   maximum_profit remains 0.

3. Why is the time complexity O(n)?
   Each price is processed once.

4. Can nested loops solve it?
   Yes, in O(n^2) time, but the greedy one-pass approach is faster.

EDGE CASES
----------
- One day: [5] -> 0.
- Decreasing prices: [7, 6, 4, 3, 1] -> 0.
- Two increasing days: [1, 2] -> 1.
- [2, 4, 1] -> 2.
- Repeated prices: [3, 3, 3] -> 0.

REVISION CHECKLIST
------------------
[ ] Initialize minimum_price = prices[0].
[ ] Initialize maximum_profit = 0.
[ ] Traverse from index 1.
[ ] Calculate prices[i] - minimum_price.
[ ] Update maximum_profit.
[ ] Update minimum_price.
[ ] Return maximum_profit.

MEMORY TRICK
------------
"Track the cheapest price so far; calculate today's selling profit."

PRACTICE
--------
LeetCode 121: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
"""


if __name__ == "__main__":
    solution = Solution()
    assert solution.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert solution.maxProfit([7, 6, 4, 3, 1]) == 0
    assert solution.maxProfit([2, 4, 1]) == 2
    assert solution.maxProfit([1, 2]) == 1
    assert solution.maxProfit([5]) == 0
    assert solution.maxProfit([3, 3, 3]) == 0
    print("All test cases passed!")
