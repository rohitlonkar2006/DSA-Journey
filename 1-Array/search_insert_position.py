def searchInsert(nums: list[int], target: int) -> int:
    for i in range(len(nums)):
        if nums[i] == target:
            return nums.index(nums[i])
        elif nums[i] <= target or target == 0 or nums[i]>=target:
            nums.append(target)
            nums.sort()
            return nums.index(target)

print(searchInsert([1001],5))