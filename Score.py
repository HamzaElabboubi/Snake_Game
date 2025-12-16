from turtle import Turtle


class Score(Turtle):
     def __init__(self, shape = "classic", undobuffersize = 1000, visible = True):
          super().__init__(shape, undobuffersize, visible)
          self.score = 0

          with open("higher_score.txt", "r") as file:     #lire la valeure stocker dans ce fichier
               self.hight_score = int(file.read())

          self.color("white")
          self.penup()
          self.goto(0,270)
          self.write(f"Score : {self.score}  Hight score : {self.hight_score}",False,"center",("arial",18,"bold"))
          self.ht()

     def Update_score(self):
        self.clear()
        self.write(f"Score : {self.score}  Hight score : {self.hight_score}",False,"center",("arial",18,"bold"))
     
     def reset(self):
         if self.score>self.hight_score:
             self.hight_score = self.score
             with open("higher_score.txt","w") as file :
                 file.write(str(self.hight_score))

         self.score = 0
         self.Update_score()

     def increment_score(self):
         self.score += 1
         self.Update_score()
     # def Game_over(self):
     #     self.goto(0,0)
     #     self.color("red")
     #     self.write(f"Game over",False,"center",("arial",18,"bold"))