x=int(input("enter number:"))
if x>=0:
   fact=1
   for i in range(1,x+1): 
      fact=fact*i
   print("factorial",fact)