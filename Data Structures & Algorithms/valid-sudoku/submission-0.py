class Solution:
    def check_rows(self,i):
        dic={}
        for j in i:
            if j!='.':
                if j in dic:
                    return False
                else:
                    dic[j]=0
        return True


    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for i in board:
            if self.check_rows(i):
                continue
            else:
                return False
        
        for j in range(len(board[0])):
            c=[]
            for i in range(len(board[0])):
                c.append(board[i][j])
            if self.check_rows(c):
                continue
            else:
                return False
        
        for box_row in range(0,9,3):
            for box_col in range(0,9,3):
                seen=set()
                for r in range(box_row,box_row+3):
                    for c in range(box_col,box_col+3):
                        val=board[r][c]
                        if val!='.':
                            if val in seen:
                                return False
                            else:
                                seen.add(val)
        return True
        


        
                

        