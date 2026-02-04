class Solution(object):
    def removeDuplicates(self, nums):
        # 如果长度小于等于 2，直接返回原长度即可
        if len(nums) <= 2:
            return len(nums)
        
        # slow 指向下一个待插入的位置
        # 前两个元素（index 0 和 1）必然会被保留
        slow = 2
        
        # fast 从索引 2 开始遍历整个数组
        for fast in range(2, len(nums)):
            # 关键逻辑：当前数 nums[fast] 与 待插入位置的前两个数 nums[slow-2] 比较
            # 如果不相等，说明 nums[fast] 还没出现超过两次
            if nums[fast] != nums[slow - 2]:
                nums[slow] = nums[fast]
                slow += 1
                
        return slow
