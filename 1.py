import sys
if len(sys.argv)!=3:
    print("usage : python script.py <principal> <time> <rate>")
    principal=10000
    time=2
    rate=2
else :
    script_name=sys.argv[0]
    principal=int(sys.argv[1])
    time=int(sys.argv[2])
    rate=int(sys.argv[3])

SI = (principal * time * rate)/100

print("simple interest is",SI)