class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums2_greater_element_map = {}
        stack = []

        for num in nums2:
            while stack and num > stack[-1]:
                top = stack.pop()
                nums2_greater_element_map[top] = num
            stack.append(num)

        return [nums2_greater_element_map.get(num, -1) for num in nums1]
