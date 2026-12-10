"""
Assignment 4: Move All Zeros to the End
Class Name: MoveZeros
Methods:
acceptList(list_data) – Accept an integer list containing zeros and non-zero values.
moveZerosToEnd() – Move all zeros to the end while maintaining the relative order of non-zero elements.
Description:
Develop a program to rearrange the list so that all zero values appear at the end.
Example:
Input: [0, 10, 0, 20, 30, 0, 40]
Output: [10, 20, 30, 40, 0, 0, 0]
Explanation:
The second method separates non-zero values from zero values and combines them in the required order.

"""

# remaining

class MoveZeros:
    def accept_list(self,list_data):
        self.list_data=list_data
    def moves_zeros_to_end(self):
        i=0
        list_data_len=len(self.list_data)
        zeros_list=[]
        zeros_list_index=0
        while i<list_data_len:
            if self.list_data[i]==0:
                zeros_list[zeros_list_index]=i
                zeros_list_index+=1
            else:
    
                self.list_data[zeros_list[0]]=self.list_data[i]
                self.list_data[i]=0
                current_zero_pos_index+=1
            i+=1
        print(self.list_data)
        
move_zeros=MoveZeros()
move_zeros.accept_list([0, 10, 0, 20, 30, 0, 40])
move_zeros.moves_zeros_to_end()

                
                
        
        
