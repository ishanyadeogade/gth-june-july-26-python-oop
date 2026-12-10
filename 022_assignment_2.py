"""

Assignment 2: Reverse an Integer List
Class Name: ReverseList
Methods:
acceptList(list_data) – Accept an integer list.
reverseList() – Reverse the elements without using the built-in reverse() method.
Description:
Develop a program to reverse the order of elements in an integer list.
Example:
Input: [10, 20, 30, 40, 50]
Output: [50, 40, 30, 20, 10]
Explanation:
The first method stores the list. The second method rearranges the elements from the last position to the first position.


"""

class ReverseList:
    def accept_list(self,list_data):
        self.list_data=list_data
    def reverse_list(self):
        length = len(self.list_data)
        length2=length/2
        i=0
        while i<length2:
            temp=self.list_data[i]
            self.list_data[i]=self.list_data[length-1-i]
            self.list_data[length-1-i]=temp
            i+=1
        print(self.list_data)

reverse_list = ReverseList()
reverse_list.accept_list([10,20,30,40,50,60,70])
reverse_list.reverse_list()

"""
[70, 60, 50, 40, 30, 20, 10]
"""

            
    
