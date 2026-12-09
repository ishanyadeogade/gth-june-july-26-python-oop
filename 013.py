
# pass dictionary in class 
class Company:
    def set_data(self,d):
        self.d=d
    def show_data(self):
        for key,value in self.d.items():
            print(key,value)

company = Company()
company.set_data({1:"Ajay",2:"Kajal",3:"Akshay"})
company.show_data()

"""
1 Ajay
2 Kajal
3 Akshay
"""
