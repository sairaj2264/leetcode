class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:

        from collections import deque

        q = deque()
        height = len(grid)
        width = len(grid[0])

        visited = [[0] * width for _ in range(height)]
        q.append((target))
        visited[target[0]][target[1]] = 1
        steps = 0
        # def bit_number(element):
        #     arr = [0] * 5

        #     for i in range(1, 5):
        #         arr[i] = element & 1
        #         element >>= 1

        #     return arr
        def bit_number(element):
            counter = 1
            arr = [0] * 5
            while element > 0 and counter < 5 and counter > 0:
                if counter == 4 and (element & 1) > 0:
                    arr[counter] = 1
                    element = element >> 1
                    counter += 1
                elif counter == 3 and (element & 1) > 0:
                    arr[counter] = 1
                    element = element >> 1
                    counter += 1
                elif counter == 2 and (element & 1) > 0:
                    arr[counter] = 1
                    element = element >> 1
                    counter += 1
                elif counter == 1 and (element & 1 ) > 0:
                    arr[counter] = 1
                    element = element >> 1
                    counter += 1
                else:
                    counter += 1
                    element = element >> 1
                    
            return arr
            
            


        def valid_point(x,y):
            if x >= height or x < 0 or y >= width or y < 0:
                return False
            return True
        def valid_end(x, y, arr):

            if x == 0 and arr[1] == 1:
                return True

            if y == width - 1 and arr[2] == 1:
                return True

            if x == height - 1 and arr[3] == 1:
                return True

            if y == 0 and arr[4] == 1:
                return True

            return False
        # def valid_end(x,y, arr):
        #     element = grid[x][y]
        #     answer = False
        #     if x == 0:
        #         if y == 0:
        #             if arr[1] == 1 or arr[4] == 1:
        #                 answer = True
        #         elif y == (width - 1):
        #             if arr[1] == 1 or arr[2] == 1:
        #                 answer = True
        #         else:
        #             if arr[1] == 1:
        #                 answer = True


        #     elif x == (height - 1):
        #         if y == 0:
        #             if arr[3] == 1 or arr[4] == 1:
        #                 answer = True
        #         elif y == (width - 1):
        #             if arr[2] == 1 or arr[3] == 1:
        #                 answer = True
        #         else:
        #             if arr[3] == 1:
        #                 answer = True
            
           
        #     elif y == (width - 1):
        #         if arr[2] == 1:
        #             answer = True

        #     elif y == 0:
        #         if arr[4] == 1:
        #             answer = True

        #     return answer
        answer = 0
        while len(q) > 0 and answer == 0:
            counter = 0
            q_length = len(q)
            steps += 1
            while counter < q_length:
                x,y = q.popleft()
                if valid_point(x,y) == True:
                    arr = bit_number(grid[x][y])
                    if valid_end(x,y,arr) == True:
                        answer = steps
                        break
                    else:
                        if arr[3] == 1:
                            if valid_point(x+1, y) == True:
                                if visited[x+1][y] == 0:
                                    visited[x+1][y] = 1
                                    q.append((x+1, y))
                        if arr[2] == 1:
                            if valid_point(x, y+1) == True:
                                if visited[x][y+1] == 0:
                                    visited[x][y+1] = 1
                                    q.append((x,y+1))

                        if arr[1] == 1:
                            if valid_point(x-1, y) == True:
                                if visited[x-1][y] == 0:
                                    visited[x-1][y] = 1
                                    q.append((x-1, y))
                        if arr[4] == 1:
                            if valid_point(x, y-1) == True:
                                if visited[x][y-1] == 0:
                                    visited[x][y-1] = 1
                                    q.append((x,y-1))
                    counter += 1
            if answer > 0:
                break

        if answer == 0:
            return -1
        return answer



        