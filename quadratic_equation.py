def quad(a,b,c):
    s1=(-b+(b**2-(4*a*c)))/(2*a*c)
    s2=(-b-(b**2-(4*a*c)))/(2*a*c)
    return s1,s2
a=int(input("enter a"))
b=int(input("enter b"))
c=int(input("enter c"))
print(quad(a,b,c))
