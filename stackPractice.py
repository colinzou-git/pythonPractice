# check if the parenthesis are valid or not (())()(())
def checkParenthesis(parenthesis):
    d = {"(" : ")"}
    stack = []
    for c in parenthesis:
        if c in d:
            stack.append(c)
            continue
        if stack == []:
            print(stack)
            return False
        stack.pop()
    if stack != []:
        print(stack)
        return False
    return True

def checkBrackets(brackets):
    d = {"(" : ")", "[": "]", "{" : "}"}
    stack = []
    for c in brackets:
        if c in d:
            stack.append(c)
            continue
        if stack == []:
            print('stack empty when trying to pop')
            return False
        if c == d[stack[-1]]:
            stack.pop()
        else:
            print('the end of bracket does not match:', stack)
            return False
    if stack != []:
        print('residues in the stack:', stack)
        return False
    return True

if __name__ == "__main__":
    parenthesis = "((()())"
    print(checkParenthesis(parenthesis))
    brackets = "(([()[](){}))"
    print(checkBrackets(brackets))
