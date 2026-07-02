class Stack:
    def __init__(self):
        self.stack=[]
        print("Stack Initialised")
    
    def isEmpty(self):
        return len(self.stack)==0
    
    def push(self,ele):
        self.stack.append(ele)
        
    def pop(self):
        if self.isEmpty():
            return "Empty stack"
        return self.stack.pop()
    
    def printStack(self):
        if self.isEmpty():
            print("Empyt stack")
            return 
        for i in range(len(self.stack)-1,-1,-1):
            print(self.stack[i])
    
    def peek(self):
        if self.isEmpty():
            print("Empty Stack")
            return
        return self.stack[-1]
    
    def size(self):
        return len(self.stack)
    
    def clearStack(self):
        self.stack=[]
    
    def search(self, ele):
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i] == ele:
                print("Element Found")
                return
        print("Element not found")
    
    def reverseString(self):
        result=""
        while not(self.isEmpty()):
            result+=self.pop()
        return result



