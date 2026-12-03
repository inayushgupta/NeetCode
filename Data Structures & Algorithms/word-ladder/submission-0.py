class Solution:

    def generatechilds(self, word):

        childs = []
        for i in range(len(word)):
            for letter in 'abcdefghijklmnopqrstuvwxyz':
                if not (letter == word[i]):
                    childs.append(word[:i] + letter + word[i+1:])

        return childs

    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:

        words = set(wordList)

        if endWord not in words:
            return 0

        visited = set([beginWord])
        queue = collections.deque([beginWord])
        moves = 1
        
        while queue:

            for _ in range(len(queue)):

                word = queue.popleft()
                childs = self.generatechilds(word)

                for child in childs:

                    if child not in words or child in visited:
                        continue
                    
                    if child == endWord:
                        return moves + 1
                    
                    visited.add(child)
                    queue.append(child)
            
            moves += 1

        return 0