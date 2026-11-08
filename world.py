from components import Snake, Food
import random as r


class World:

    def __init__(self,width, height):

        self.height = height

        self.width = width

        x_head = self.width//2

        y_head = self.height//2

        #Important Params , but not needed to create the world itself 

        self.score = 0

        self.status = "alive"

        self.snake = Snake(body = [(x_head,y_head),((x_head-1),y_head),((x_head-2),y_head)], dxn = [1,0])

        self.spawn_food(1,1)


    def spawn_food(self,points,growth):

        self.food = Food(pos = (r.randint(0,(self.width-1)), r.randint(0,(self.height-1))), points = points, growth = growth)

        while self.food.pos in self.snake.body:

                self.food.pos = (r.randint(0,(self.width-1)), r.randint(0,(self.height-1)))

    def step(self,direction):

         if direction is not None:

            self.snake.turn(direction)

         self.snake.move()

         head = self.snake.body[0]

         x_head,y_head = head

         #death checks 

         if 0 > x_head or x_head >= self.width:

              self.status = "dead"

              return

         elif 0 > y_head or y_head >= self.height:

              self.status = "dead"

              return

         elif head in self.snake.body[1:]:

              self.status = "dead"

              return

         #eat check

         if self.snake.body[0] == self.food.pos:

              self.snake.grow(self.food.growth) 

              self.score += self.food.points

              self.spawn_food(1,1)



if __name__ == "__main__":

    world = World(15,10)

    print(f"Initial Snake Location is {world.snake.body}")

    print(f"Initial Food Location is {world.food.pos}")

    print('-'*50)

    print('Initiating Collision Test')

    while world.status == "alive":

         world.step(None)

         print(f"Snake Position is {world.snake.body}")


    print("Ze Snake is Dead!")

    print("-"*50)

    print("Initiating Eating Test")

    print(f"Initial Score : {world.score}")

    world = World(10,10)

    world.food.pos = (8,5)

    while world.status == "alive":

         world.step(None)

         print(f"Snake Position is {world.snake.body}")

         if len(world.snake.body) >3:

              print("Ze Snake has eaten!")
              print(f"Current Score: {world.score}")
              break
    
    print('-'*50)