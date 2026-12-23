class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        total_apples=sum(apple)
        total=0
        c=0
        capacity.sort(reverse=True)
        for i in capacity:
            total+=i
            c+=1
            if total>=total_apples:
                break
        return c