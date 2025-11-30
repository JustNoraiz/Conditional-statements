ap=int(input("Enter the actual price"))
sp=int(input("Enter the selling price"))
if sp > ap:
    profit=sp-ap
    print("It is a profit of",profit)
else :
    loss=ap-sp
    print("It is a loss of",loss)   