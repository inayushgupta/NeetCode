class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        numconv = {chr(num): num - 97 for num in range(97, 123)}
        revmap = {value: key for key, value in numconv.items()}
        graph = [[] for _ in range(26)]
        states = [0] * 26
        res = ""

        i = 0
        while i < len(words) - 1:
            word1 = words[i]
            word2 = words[i + 1]

            if len(word1) > len(word2) and word1.startswith(word2):
                return ""

            for c1, c2 in zip(word1, word2):
                if c1 != c2:
                    graph[numconv[c1]].append(numconv[c2])
                    break

            i += 1

        def dfs(node):
            nonlocal res

            match states[node]:

                case 2:
                    return True

                case 1:
                    return False

                case 0:
                    states[node] = 1

                    for child in graph[node]:
                        if not dfs(child):
                            return False

            states[node] = 2
            res += revmap[node]
            return True

        iterover = set("".join(words))

        for c in iterover:
            i = numconv[c]

            if states[i] == 2:
                continue

            if not dfs(i):
                return ""

        return res[::-1]