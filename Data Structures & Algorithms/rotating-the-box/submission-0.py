class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        
        m, n = len(boxGrid), len(boxGrid[0])

        for row in range(m):
            count = 0
            index = None
            for col in range(n):

                item = boxGrid[row][col]
                match item:
                    case '#':
                        if count == 0:
                            index = col
                        count += 1
                        boxGrid[row][col] = '.'
                    case '*':
                        if count != 0:
                            for i in range(index, col):
                                boxGrid[row][i] = '.' 
                            for i in range(col-1, index-1, -1):
                                if count == 0:
                                    break
                                boxGrid[row][i] = '#'
                                count -= 1
                            count = 0
            
            if count != 0:
                
                for i in range(col, index-1, -1):
                    if count == 0:
                        break
                    boxGrid[row][i] = '#'
                    count -= 1
            
        
        rotated = [list(row) for row in zip(*boxGrid[::-1])]



        return rotated
                        