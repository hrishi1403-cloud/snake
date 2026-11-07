

# Snake is supposed to contain information about the coordinates of the body 

# Let's start with a 10x10 grid made by rows (0,9) and cols (0,9)

# body = [(3,5),(4,5),(5,5)] #Maybe we can add starting coordinates default length = 3 units and it moves right

# dir = [1,0] # (x,y)


class Snake:

    def __init__(self, body, dxn):

        self.body = list(body)

        self.dxn = dxn

        self.growthstate = 0


    def move(self):

        x,y = self.body[0]
        
        dx,dy = self.dxn

        newspot = (x+dx , y+dy)

        self.body.insert(0, newspot)

        if self.growthstate == 0:

            self.body.pop()

        else:

            self.growthstate -= 1 

            
    def grow(self,amount):

        self.growthstate += amount


    def turn(self,key):

        dx,dy = key

        x,y = self.body[0]

        z = (x+dx,y+dy)


        if self.body[1] == z:

            pass

        else:

            self.dxn = key


class Food:

    def __init__(self,pos,points,growth):

        self.pos = pos

        self.points = points

        self.growth = growth

if __name__ == "__main__":

    snake = Snake(body = [(5,5),(4,5), (3,5)], dxn = [1,0])

    snake.grow(2)

    counter = 0

    while counter <3:

        snake.move()

        print("-"*50)

        print(f"Move {counter+1}")

        print(f"Cells occupied by the Snake's body is {snake.body}")

        print(f"It's length is {len(snake.body)}")

        print("-"*50)

        counter += 1
        
    print('-'*50)

    print('Move 4')

    snake.turn([1,0])

    snake.move()

    print(f"Cells occupied by the Snake's body is {snake.body}")
    
    print(f"It's length is {len(snake.body)}")

    print('-'*50)

    print('Move 5:Reversal Test')

    snake.turn([-1,0])

    snake.move()

    print(f"Cells occupied by the Snake's body is {snake.body}")
        
    print(f"It's length is {len(snake.body)}")

    print('-'*50)

    print('Move 6:Real Turn')
    
    snake.turn([0,1])

    snake.move()

    print(f"Cells occupied by the Snake's body is {snake.body}")
        
    print(f"It's length is {len(snake.body)}")

    print('-'*50)
    


            
 



            

