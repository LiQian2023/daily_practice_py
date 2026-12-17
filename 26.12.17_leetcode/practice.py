# 2026.12.17力扣网刷题
# 442. 数组中重复的数据——数组、哈希表、排序——中等
# 给你一个长度为 n 的整数数组 nums ，其中 nums 的所有整数都在范围[1, n] 内，且每个整数出现 最多两次 。请你找出所有出现 两次 的整数，并以数组形式返回。
# 你必须设计并实现一个时间复杂度为 O(n) 且仅使用常量额外空间（不包括存储输出所需的空间）的算法解决此问题。
# 示例 1：
# 输入：nums = [4, 3, 2, 7, 8, 2, 3, 1]
# 输出：[2, 3]
# 示例 2：
# 输入：nums = [1, 1, 2]
# 输出：[1]
# 示例 3：
# 输入：nums = [1]
# 输出：[]
# 提示：
# n == nums.length
# 1 <= n <= 10^5
# 1 <= nums[i] <= n
# nums 中的每个元素出现 一次 或 两次
from typing import List
class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        hash = {}
        for num in nums:
            if num not in hash:
                hash[num] = 1
            else:
                hash[num] += 1
        ans = []
        for key, value in hash.items():
            if value > 1:
                ans.append(key)
        return ans