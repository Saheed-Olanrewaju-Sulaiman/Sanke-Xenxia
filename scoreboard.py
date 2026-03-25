from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier",20,"normal")
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.score =0
        with open("/home/saheed/Desktop/data.txt") as data:
            self.highscore = int(data.read())
        self.penup()
        self.goto(0,270)
        self.write_score()

        # self.write(f"Score = 0", move=False,align="center")
        # self.update_score()
    def write_score(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.highscore}", move=False,align="center", font= FONT)

    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
            with open("/home/saheed/Desktop/data.txt", mode= "w") as data:
                data.write(f"{self.highscore}")

        self.score = 0  
        self.write_score()  
            
    # def game_over(self):
    #     self.goto(0,0)
    #     self.write(f"Game Over", move=False,align="center", font= FONT)
             
    def update_score(self):
        self.clear()
        self.score+=1
        self.write_score()


