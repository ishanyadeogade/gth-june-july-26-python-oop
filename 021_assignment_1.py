"""

Assignment 1: Find the Second Maximum Element
Class Name: SecondMaximum
Methods:
acceptList(list_data) – Accept an integer list and store it inside the class.
findSecondMaximum() – Find and display the second-largest distinct element from the list.
Description:
Develop a Python class to find the second maximum element without sorting the list.
Example:
Input: [10, 45, 20, 80, 60, 80]
Output: Second Maximum = 60
Explanation:
The first method accepts the list. The second method compares the elements and identifies the largest and second-largest distinct values.


"""

class SecondMaximum:
    def accept_list(self,list_data):
        self.list_data=list_data
    def find_second_maximum(self):
        max=sec_max=self.list_data[0]
        i=1
        list_data_len= len(self.list_data)
        while i<list_data_len:
            temp = self.list_data[i]
            if temp>max:
                sec_max=max
                max=temp
            elif temp<max and temp>sec_max:
                sec_max=temp
            i+=1
        print(sec_max)
          
            
second_max = SecondMaximum()
second_max.accept_list([10,5,2,3,100,90,110,90])
second_max.find_second_maximum()

"""
100
"""



