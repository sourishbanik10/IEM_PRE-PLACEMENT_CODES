def find_celebrity(M):
    n = len(M)
    candidate = 0

    # Step 1: Find the potential celebrity
    for i in range(1, n):
        if M[candidate][i] == 1:
            candidate = i

    # Step 2: Verify the candidate
    for i in range(n):
        if i != candidate:
            if M[candidate][i] == 1 or M[i][candidate] == 0:
                return -1  # Not a celebrity

    return candidate

M=[[1,0,1],[0,1,1],[0,0,1]]
result=find_celebrity(M)
if result==-1:
    print("No celebrity is there")
else:
    print("celebrity is",result+1)
    
