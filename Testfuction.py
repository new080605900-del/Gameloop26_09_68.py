x=100
def acttack(n):
    global x
    if n>=0:
        x = x - n
        if x<=0:
            return "0"
        return x
    else:
        return "error"
    
while x>0:
    n = int(input("damage for x"))
    result = acttack(n)
    print(f"now x is {result}")
    if x == 0:
        print("game over")
        break