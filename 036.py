
from typing import final

class Bank:

    @final
    def acc_open_doc(self):
        print("Adhar/Pan/Driving Licence")

    def loan_tenuar(self):
        self.dur=20

class NationalizeBank(Bank):
    def loan_tenuar(self):
        self.dur=30
        print("Loan duration by NationalizeBank ",self.dur)

class CooperativeBank(Bank):
    def loan_tenuar(self):
        self.dur=50
        print("Loan duration by CooperativeBank ",self.dur)

n = NationalizeBank()
n.loan_tenuar()

c = CooperativeBank()
c.loan_tenuar()

"""

PS D:\Workspace\workspace-python\gth-june-july-26-python-oop> mypy 036.py
Success: no issues found in 1 source file
PS D:\Workspace\workspace-python\gth-june-july-26-python-oop> python 036.py
Loan duration by NationalizeBank  30
Loan duration by CooperativeBank  50

"""




