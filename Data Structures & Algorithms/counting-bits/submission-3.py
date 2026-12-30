class Solution:
    def countBits(self, n: int) -> List[int]:
        # Do it again










        output = [0]
        offset = 1

        for i in range(1, n+1):
            if offset * 2 == i:
                offset = i
            output.append(1 + output[i - offset])
        
        return output
