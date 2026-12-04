class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        
        flowerbed = [0] + flowerbed + [0]
        pre = 0

        for i in range(1, len(flowerbed)-1):

            curr = flowerbed[i]

            nex = flowerbed[i+1]
            if pre == 0 and nex == 0 and curr == 0:
                n -= 1
                pre = 1
            else:
                pre = curr

        return n <= 0
            