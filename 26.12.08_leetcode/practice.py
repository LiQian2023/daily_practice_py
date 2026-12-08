# 2026.12.08力扣网刷题
# 168. Excel 表列名称——数学、字符串——简单
# 给你一个整数 columnNumber ，返回它在 Excel 表中相对应的列名称。
# 例如：
# A -> 1
# B -> 2
# C -> 3
# ...
# Z -> 26
# AA -> 27
# AB -> 28
# ...
# 示例 1：
# 输入：columnNumber = 1
# 输出："A"
# 示例 2：
# 输入：columnNumber = 28
# 输出："AB"
# 示例 3：
# 输入：columnNumber = 701
# 输出："ZY"
# 示例 4：
# 输入：columnNumber = 2147483647
# 输出："FXSHRXW"
# 提示：
# 1 <= columnNumber <= 2^31 - 1

class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        ans = []
        while columnNumber > 0:
            columnNumber -= 1
            num = columnNumber % 26
            ans.insert(0, chr(num + 65))
            columnNumber = columnNumber // 26
        return ''.join(ans)