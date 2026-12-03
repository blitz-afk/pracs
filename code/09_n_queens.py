N= 1
board = [[0]*N for _ in range(N)]
board

def isSafe(row,col,board):
    #check above column
    for i in board[row]:
        if board[i][col] == 1:
            return False;
    #check leftdiagonal
    i,j=row-1,col-1
    while i>=0 and j >=0:
        if board[i][j] ==1:
            return False
        i-=1
        j-=1
    #check rightdiagonal
    i,j=row-1,col+1
    while i>=0 and j <len(board[0]):
        if board[i][j] ==1:
            return False
        i-=1
        j+=1

        
    return True

def solve(row,board,N):
    if row==N:
        return True
    for i in range(N):
        if isSafe(row,i,board):
            board[row][i] =1

            if solve(row+1,board,N):
                return True

            board[row][i]=0
    return False

solve(0,board,N)
