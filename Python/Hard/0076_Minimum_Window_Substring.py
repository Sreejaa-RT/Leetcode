class Solution:
    def minWindow(self, s: str, t: str) -> str:
        needed={}
        for ch in t:
            needed[ch]=needed.get(ch,0)+1
        formed=0
        mini=float('inf')
        ans=""
        required=len(needed)
        left=0
        freq={}
        for right in range(len(s)):
            ch=s[right]
            freq[ch]=freq.get(ch,0)+1
            if ch in needed and freq[ch]==needed[ch]:
                formed+=1
            while formed==required:
                length=right-left+1
                if length<mini:
                    mini=length
                    ans=s[left:right+1]
                outgoing=s[left]
                freq[outgoing]-=1
                if outgoing in needed and freq[outgoing]<needed[outgoing]:
                    formed-=1
                left+=1
        return ans