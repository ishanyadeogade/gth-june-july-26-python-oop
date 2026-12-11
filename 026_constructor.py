
"""
Example: WAP creates class name as Fibo with one default constructor, and one method name as showFib() and this method can display the fibonacci series.
"""

class Fibo:
    def __init__(self):
        self.f1=0
        self.f2=1
        print(self.f1,"\t",self.f2,end="\t")
    def show_fib(self,no):
        i=1
        while i<no-1:
            self.fib=self.f1+self.f2
            print(self.fib,end="\t")
            self.f1=self.f2
            self.f2=self.fib
            i+=1
            
        
        
fib = Fibo()
fib.show_fib(5)
