class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        freq={}
        left=0
        maxi=0
        for right in range(len(fruits)):
            ch=fruits[right]
            freq[ch]=freq.get(ch,0)+1
            while len(freq)>2:
                outgoing=fruits[left]
                freq[outgoing]-=1
                if freq[outgoing]==0:
                    del freq[outgoing]
                left+=1
            length=right-left+1
            maxi=max(maxi,length)
        return maxi