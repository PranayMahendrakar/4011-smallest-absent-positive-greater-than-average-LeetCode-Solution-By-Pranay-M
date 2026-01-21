class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        avg = sum(nums) / len(nums)
        num_set = set(nums)
        # Start from max(1, floor(avg) + 1) to ensure positive and > avg
        candidate = max(1, int(avg) + 1) if avg == int(avg) else max(1, int(avg) + 1)
        if avg < 0:
            candidate = 1
        elif avg != int(avg):
            candidate = max(1, int(avg) + 1)
        else:
            candidate = max(1, int(avg) + 1)
        while candidate in num_set:
            candidate += 1
        return candidate