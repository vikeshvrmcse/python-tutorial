class Phone:
    def set_color(self,color):
        self.color=color
    def set_cost(self,cost):
        self.cost=cost
    def show_color(self):
        return self.color
    def show_cost(self):
        return self.cost
    def make_call(self):
        print("Make a call")
    def play_game(self):
        print("Playing a game")

p2=Phone()
p2.set_color("Dark Blue")
p2.set_cost(30000)
print(p2.show_color())
print(p2.show_cost())
p2.make_call()
p2.play_game()