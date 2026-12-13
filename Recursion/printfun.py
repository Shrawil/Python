# A Python 3 program to emonstrate working of
# recursion

def printFun(test):

    if (test < 1):
        return
    else:

        print(test, end=" ")
        printFun(test-1)  
        print(test, end=" ")
        return

# Driver Code
test = 3
printFun(test)