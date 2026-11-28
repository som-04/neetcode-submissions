class Solution:
    def checkValidString(self, s: str) -> bool:
        mn_open = 0
        mx_open = 0

        for i in s:
            if i == "(":
                mn_open += 1
                mx_open += 1
            elif i == ")":
                mn_open = max(0, mn_open-1)
                mx_open -= 1
            else:  
                mn_open = max(0, mn_open - 1)  
                mx_open += 1  
            
            
            if mx_open < 0:
                return False
        
        
        return mn_open == 0
             
