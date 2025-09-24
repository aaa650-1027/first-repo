def fizzbuzz(n1):
    if n1 % 3 == 0 and n1% 5 ==0:
        print("FizzBuzz")
        return n1
    if n1 % 3 == 0:
         print("Fizz")
         return n1
    if n1 % 5 ==0:
     print("Buzz")
     return n1
    else:
      print("its not divisible by any",n1)
      return n1
        
           
def validinput(n1):
   if n1.isdigit():
      return True
   else:
      print("Invalid Input")
      return False
       
       

def main():
    while True:
        num = input("Input a number that can be divided by 3 and 5: ")
        if validinput(num) == True:
            num = int(num)
            num= fizzbuzz(num) 
            ans = input("Do you want to use the code again: ")
            if ans.lower() != "yes":
                break
        else:
            return False
         
if __name__ == '__main__':
   main()