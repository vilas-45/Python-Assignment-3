#1 Write a function to accept the number and return their multiplication 

def Addition(no1,no2):
   sum=0
   sum=no1*no2
   return sum    
   
def ganesh():
   valus1=int(input("enter 1st number:"))
   valus2=int(input("enter 2nd number:"))

   Ans = Addition(valus1,valus2)
   
   print("The total is :",Ans)

if __name__ == "__main__":
   ganesh()

#------->OUTPUT
#enter 1st number:12
#enter 2nd number:2
#The total is : 24