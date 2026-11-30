def find_solution(available_time, projects):
    col = int(available_time+1)
    row = int(len(projects)+1)

    dp = [[0 for _ in range(col)] for _ in range(row)]
    solution = []

    def solve(i,j):
        if j < 0:
            return float("-inf")
        
        elif i==0 or j==0: #base case
            return 0
        
        elif dp[i][j] != 0:
            return dp[i][j]
        
        else:
            result = max((projects[i-1]["value"] + solve(i-1, j-projects[i-1]["time"])), solve(i-1,j)) 
            dp[i][j] = result
            return result

    def construct(i,j):
        if i==0 or j==0:
            return
        if dp[i][j] == dp[i-1][j]:
            construct(i-1,j)
        else:
            solution.append(projects[i-1])
            construct(i-1,j-projects[i-1]["time"])

    solve(row-1,col-1)
    construct(row-1,col-1)

    return solution
