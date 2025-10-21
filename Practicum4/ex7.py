kirill,arina,sergey=map(int,input().split())
if kirill>(arina and sergey):
    print(kirill)
else:
    if arina>(kirill and sergey):
        print(arina)
    else:
        print(sergey)
