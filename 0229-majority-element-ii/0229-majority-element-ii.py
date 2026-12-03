class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        a = b = None
        c1 = c2 = 0

        for i in nums:
            if i == a:
                c1 += 1
            elif i == b:
                c2 += 1
            elif c1 == 0:
                a = i
                c1 = 1
            elif c2 == 0:
                b = i
                c2 = 1
            else:
                c1 -= 1
                c2 -= 1

        ans = []

        for i in [a, b]:
            if i is not None and nums.count(i) > len(nums) // 3:
                if i not in ans:
                    ans.append(i)

        return ans