class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        right = len(numbers) - 1
        for index, x in enumerate(numbers):
            remainder = target - x	
            tempRight = right
            while tempRight > index:
                v = numbers[tempRight]
                if v == remainder:
                    return [index+1, tempRight+1]
                elif v > remainder:
                    right -= 1
                else:
                    break
                tempRight -= 1
