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



if __name__ == "__main__":

    world = World(15,10)

    print(f"Initial Snake Location is {world.snake.body}")

    print(f"Initial Food Location is {world.food.pos}")