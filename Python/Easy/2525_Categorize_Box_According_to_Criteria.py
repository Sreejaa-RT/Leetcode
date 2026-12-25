class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        bulky=False
        heavy=False
        a=""
        if mass>=100:
            heavy=True
        if length>=10**4 or width>=10**4 or height>=10**4 or mass>=10**4 or length*width*height>=10**9:
            bulky=True
        if bulky and heavy:
            a="Both"
        elif not bulky and not heavy:
            a="Neither"
        elif bulky and not heavy:
            a="Bulky"
        elif heavy and not bulky:
            a="Heavy"
        return a