# Time Complexity : O(N * L) to build graph and O(V + E ) to traverse the graph. 
# (N is number of words, L is average word length, V Vertices and E Edges)
# Space Complexity : O(V + E)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Your code here along with comments explaining your approach
# Using topological sort. Combination of verifying alien dictionary and course schedule
# Topological Sort using Kahn's Algorithm


from collections import deque
class Solution:
    def alienOrder(self, words: List[str]) -> str:
        letterdict = {}
        indegree = [0] * 26
        # Initialize all unique characters as vertices
        for word in words:
            for ch in word:
                letterdict[ch] = set()
        # Build the directed graph by comparing adjacent words
        for i in range(len(words)-1):
            if len(words[i]) > len(words[i+1]) and words[i].startswith(words[i+1]):
                return ""
            for j in range(min(len(words[i]), len(words[i+1]))):
                # The first mismatching character determines the ordering
                if words[i][j] != words[i+1][j]:
                    u = words[i][j]
                    v = words[i+1][j]
                    # Add only unique edges and update indegree
                    if v not in letterdict[u]:
                        letterdict[u].add(v)
                        indegree[ord(v) - ord('a')] += 1
                    break
        queue = deque()
        result = []
        # Add all characters with zero indegree to the queue
        for key in letterdict:
            if indegree[(ord(key) - ord('a'))] == 0:
                queue.append(key)
        # Perform BFS topological sorting
        while queue:
            key = queue.popleft()
            result.append(key)
            # Reduce the indegree of neighboring characters
            # Add the neighbor when all its dependencies are resolved
            for ch in letterdict[key]:
                indegree[ord(ch) - ord('a')] -= 1
                if indegree[ord(ch) - ord('a')] == 0:
                    queue.append(ch)
         # If not all vertices are processed, the graph contains a cycle
        if len(result) != len(letterdict):
            return ""
        # Return the valid alien dictionary ordering
        return ''.join(result)

        
        
