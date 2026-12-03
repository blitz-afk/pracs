def objFn(x):
    return -(x-3)**2+10

def hillC(start,step=1):
    curr = start
    
    while True : 
        output = objFn(curr)
        
        leftIn = curr-step
        rightIn = curr + step
    
        leftO = objFn(leftIn)
        rightO = objFn(rightIn)

        if leftO > output and leftO >= rightO:
            curr = leftIn
        elif rightO > output:
            curr= rightIn
        else :
            break

    return curr , objFn(curr)

start=0
state,value = hillC(start)

print("Initial state ", start)
print("Final state ", state)
print("Max value ", value)
