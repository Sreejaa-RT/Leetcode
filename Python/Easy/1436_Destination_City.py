class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        for i in range(len(paths)):
            dest=paths[i][1]
            found=False
            for j in range(len(paths)):
                if dest==paths[j][0]:
                    found=True
                    break
            if not found:
                return dest