
"""
WAP to create class name as Player with field id,name and run and create 5 player object and store in list collection and find the player whose run is greater than 2000
class Player:

"""

class Player:
    def set_player(self,id,name,run):
        self.id=id
        self.name=name
        self.run=run
        
    def show_player(self):
        print(self.id,self.name,self.run)
        
p1 = Player()
p1.set_player(1,"Ajay",3000)

p2=Player()
p2.set_player(2,"Akshay",1000)

p3 = Player()
p3.set_player(3,"Vijay",2500)

p4= Player()
p4.set_player(4,"Sushant",5000)

p5= Player()
p5.set_player(5,"Varun",1500)

player_list=[p1,p2,p3,p4,p5]

for player in player_list:
    if(player.run>2000):
        player.show_player()
        
"""

1 Ajay 3000
3 Vijay 2500
4 Sushant 5000

"""

