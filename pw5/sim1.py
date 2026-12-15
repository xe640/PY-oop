import turtle
import random

class World:
    def __init__(self, mX, mY):
        self.__maxX = mX
        self.__maxY = mY
        self.__thingList : list[LivingThing] = []
        self.__grid = []
        self.__lifeFormCount : dict[type, int] = {}
        self.__timeElapsed : int = 0
        self.__dataLog : list[tuple[int, int, int]] = []

        for aRow in range(self.__maxY):
            row = []
            for aCol in range(self.__maxX):
                row.append(None)
            self.__grid.append(row)

        self.__wTurtle = turtle.Turtle()
        self.__wScreen = turtle.Screen()
        self.__wScreen.setworldcoordinates(0, 0, self.__maxX - 1, 
                                           self.__maxY - 1)
        self.__wScreen.addshape('pw5/Bear.gif')
        self.__wScreen.addshape('pw5/Fish.gif')
        self.__wScreen.addshape('pw5/Plant.gif')
        self.__wTurtle.hideturtle()
        
    def draw(self):
        self.__wScreen.tracer(0)
        self.__wTurtle.forward(self.__maxX - 1)
        self.__wTurtle.left(90)
        self.__wTurtle.forward(self.__maxY - 1)
        self.__wTurtle.left(90)
        self.__wTurtle.forward(self.__maxX - 1)
        self.__wTurtle.left(90)
        self.__wTurtle.forward(self.__maxY - 1)
        self.__wTurtle.left(90)
        for i in range(self.__maxY - 1):
            self.__wTurtle.forward(self.__maxX - 1)
            self.__wTurtle.backward(self.__maxX - 1)
            self.__wTurtle.left(90)
            self.__wTurtle.forward(1)
            self.__wTurtle.right(90)
        self.__wTurtle.forward(1)
        self.__wTurtle.right(90)
        for i in range(self.__maxX - 2):
            self.__wTurtle.forward(self.__maxY - 1)
            self.__wTurtle.backward(self.__maxY - 1)
            self.__wTurtle.left(90)
            self.__wTurtle.forward(1)
            self.__wTurtle.right(90)
        self.__wScreen.tracer(1)

    def removeDelay(self):
        self.__wScreen.delay(0)

    def resetDelay(self):
        self.__wScreen.delay(10)

    def addThing(self, aThing : LivingThing, x, y):
        aThing.setX(x)
        aThing.setY(y)
        self.__grid[y][x] = aThing       #add life-form to grid
        aThing.setWorld(self)
        self.__thingList.append(aThing)  #add to list of life-forms
        aThing.appear()
        if type(aThing) in self.__lifeFormCount.keys():
            self.__lifeFormCount[type(aThing)] = self.__lifeFormCount[type(aThing)] + 1
        else:
            self.__lifeFormCount[type(aThing)] = 1


    def delThing(self, aThing : LivingThing):
        aThing.hide()
        self.__grid[aThing.getY()][aThing.getX()] = None
        self.__thingList.remove(aThing)
        self.__lifeFormCount[type(aThing)] = self.__lifeFormCount[type(aThing)] - 1

    def getThingCount(self, typeOfThing : type) -> int:
        if typeOfThing in self.__lifeFormCount.keys():
            return self.__lifeFormCount[typeOfThing]
        else:
            return 0

    def moveThing(self, oldX, oldY, newX, newY):
        self.__grid[newY][newX] = self.__grid[oldY][oldX]
        self.__grid[oldY][oldX] = None

    def getMaxX(self):
        return self.__maxX

    def getMaxY(self):
        return self.__maxY

    def liveALittle(self):
        if self.__thingList != [ ]:
           self.__dataLog.append((self.__timeElapsed, self.getThingCount(Fish), self.getThingCount(Bear)))
           aThing = random.randrange(len(self.__thingList))
           
           randomThing = self.__thingList[aThing]
           randomThing.liveALittle()
           self.__timeElapsed += 1

    def emptyLocation(self, x, y):
        if self.__grid[y][x] == None:
            return True
        else:
            return False

    def lookAtLocation(self, x, y):
        return self.__grid[y][x]

    def freezeWorld(self):
        self.__wScreen.exitonclick()

    def outputLog(self):
        with open("log.txt", "w") as f:
            out : str = "Time | Fish | Bears\n"
            for record in self.__dataLog:
                out += f"{record[0]}    | {record[1]}    | {record[2]} \n"
            f.write(out)



class LivingThing:
    def __init__(self):
        self._turtle = turtle.Turtle()
        self._turtle.up()
        self._turtle.hideturtle()

        self._xPos = 0
        self._yPos = 0
        self._world : World | None = None

        self._offsetList = [(-1,1), (0,1), (1,1),
                            (-1,0),        (1,0),
                            (-1,-1),(0,-1),(1,-1)]

    def setX(self, newX):
        self._xPos = newX

    def setY(self, newY):
        self._yPos = newY

    def getX(self):
        return self._xPos

    def getY(self):
        return self._yPos

    def setWorld(self, aWorld):
        self._world = aWorld

    def appear(self):
        self._turtle.goto(self._xPos, self._yPos)
        self._turtle.showturtle()

    def hide(self):
        self._turtle.hideturtle()

    def moveAndCollide(self, newX, newY):
        if self._world is None:
            pass
        elif self._world.emptyLocation(newX, newY):
            self._world.moveThing(self._xPos, self._yPos, newX, newY)
            self._xPos = newX
            self._yPos = newY
            self._turtle.goto(self._xPos, self._yPos)

    def getAdjacentList(self) -> list[LivingThing | None]:
        if self._world is None:
            return [None]
        else:
            foundList : list[LivingThing | None]  = []
            for offset in self._offsetList:
                newX = self._xPos + offset[0]
                newY = self._yPos + offset[1]
                if 0 <= newX < self._world.getMaxX()  and \
                    0 <= newY < self._world.getMaxY():
                    foundList.append(self._world.lookAtLocation(newX, newY))
            return foundList

    def getRandomOffset(self) -> tuple[int, int]:
        if self._world is None:
            return (0, 0)
        else:
            randomOffsetIndex = random.randrange(len(self._offsetList))
            randomOffset = self._offsetList[randomOffsetIndex]
            nextX = self._xPos + randomOffset[0]
            nextY = self._yPos + randomOffset[1]
            while not (0 <= nextX < self._world.getMaxX() and \
                    0 <= nextY < self._world.getMaxY() ):
                randomOffsetIndex = (randomOffsetIndex + 1) % 8
                randomOffset = self._offsetList[randomOffsetIndex]
                nextX = self._xPos + randomOffset[0]
                nextY = self._yPos + randomOffset[1]

            if self._world.emptyLocation(nextX, nextY):
                return randomOffset
            else:
                return (0, 0)

    def liveALittle(self):
        pass

class Plant(LivingThing):
    def __init__(self):
        super().__init__()
        self._turtle.shape("pw5/Plant.gif")

        self.__breedTick = 0

    def liveALittle(self):
        adjPlants = 0
        for thing in self.getAdjacentList():
            if isinstance(thing, Plant):
                    adjPlants += 1

        if self._world is None:
            pass
        else:

            if adjPlants >= 4:   # die from overcrowding
                self._world.delThing(self)
            else:
                self.__breedTick = self.__breedTick + 1
                if self.__breedTick >= 3:  
                    self.tryToBreed()

    def tryToBreed(self):
        if self._world is None:
            pass
        else:
            offset = self.getRandomOffset()
            if offset != (0, 0):
                self._world.removeDelay()
                childThing = Plant()
                self._world.addThing(childThing, self._xPos + offset[0], self._yPos + offset[1])
                self.__breedTick = 0     #reset breedTick
                self._world.resetDelay()

class Fish(LivingThing):
    def __init__(self):
        super().__init__()
        self._turtle.shape("pw5/Fish.gif")

        self.__breedTick = 0
        self.__starveTick = 0

    def liveALittle(self):
        adjFish = 0  #count adjacent Fish
        for thing in self.getAdjacentList():
            if isinstance(thing, Fish):
                    adjFish = adjFish + 1

        if self._world is None:
            pass
        else:

            if adjFish >= 2 or self.__starveTick >= 12:   #if 2 or more adjacent Fish, die
                self._world.delThing(self)
            else:
                self.__breedTick = self.__breedTick + 1
                if self.__breedTick >= 5 and self.__starveTick <= 3:  #breed if full
                    self.tryToBreed()

                self.tryToMove()            #try to move
                self.tryToEat()

    def tryToBreed(self):
        if self._world is None:
            pass
        else:
            offset = self.getRandomOffset()
            if offset != (0, 0):
                self._world.removeDelay()
                childThing = Fish()
                self._world.addThing(childThing, self._xPos + offset[0], self._yPos + offset[1])
                self.__breedTick = 0     #reset breedTick
                self._world.resetDelay()

    def tryToMove(self):
        if self._world is None:
            pass
        else:
            offset = self.getRandomOffset()
            if offset != (0, 0):
                self.moveAndCollide(self._xPos + offset[0], self._yPos + offset[1])

    def tryToEat(self):
        adjFood = []     #create list of adjacent prey
        for thing in self.getAdjacentList():
            if isinstance(thing, Plant):
                adjFood.append(thing)

        if len(adjFood) > 0 and self._world:  #if any Fish are adjacent, pick random Fish to eat
            randomPrey = adjFood[random.randrange(len(adjFood))]
            preyX = randomPrey.getX()
            preyY = randomPrey.getY()

            self._world.delThing(randomPrey)
            self.moveAndCollide(preyX, preyY)
            self.__starveTick = 0
        else:
            self.__starveTick = self.__starveTick + 1

class Bear(LivingThing):
    def __init__(self):
        super().__init__()
        self._turtle.shape("pw5/Bear.gif")

        self.__starveTick = 0
        self.__breedTick = 0
        self.__energy : int = 6

    def tryToBreed(self):
        if self.__energy < 6:
            pass
        if self._world is None:
            pass
        else:
            offset = self.getRandomOffset()
            if offset != (0, 0):
                self._world.removeDelay()
                childThing = Bear()
                self._world.addThing(childThing, self._xPos + offset[0], self._yPos + offset[1])
                self.__breedTick = 0     #reset breedTick
                self.__energy -= 3
                self._world.resetDelay()

    def tryToMove(self):
        if self._world is None:
            pass
        else:
            offset = self.getRandomOffset()
            if offset != (0, 0):
                self.__energy -= 1
                self.moveAndCollide(self._xPos + offset[0], self._yPos + offset[1])

    def liveALittle(self):
        self.__breedTick = self.__breedTick + 1
        if self.__breedTick >= 8:  #if alive 8 or more ticks, breed
            self.tryToBreed()

        self.tryToEat()

        if (self.__starveTick == 10 or self.__energy <= 0) and self._world:  #if not eaten for 10 ticks or out of energy, die
            self._world.delThing(self)
        else:
            self.tryToMove()

    def tryToEat(self):
        adjPrey = []     #create list of adjacent prey
        for thing in self.getAdjacentList():
            if isinstance(thing, Fish):
                adjPrey.append(thing)

        if len(adjPrey) > 0 and self._world:  #if any Fish are adjacent, pick random Fish to eat
            randomPrey = adjPrey[random.randrange(len(adjPrey))]
            preyX = randomPrey.getX()
            preyY = randomPrey.getY()

            self._world.delThing(randomPrey)  #delete the Fish
            self.moveAndCollide(preyX, preyY)            #move to the Fishs location
            self.__starveTick = 0
            self.__energy += 5
        else:
            self.__starveTick = self.__starveTick + 1

def mainSimulation():
    numberOfBears = 10
    numberOfFish = 10
    numberOfPlants = 7
    worldLifeTime = 10000
    worldWidth = 50
    worldHeight = 25
 

    myWorld = World(worldWidth, worldHeight)
    myWorld.draw()
    myWorld.removeDelay()

    for i in range(numberOfFish):
        newFish = Fish()
        x = random.randrange(myWorld.getMaxX())
        y = random.randrange(myWorld.getMaxY())
        while not myWorld.emptyLocation(x, y):
            x = random.randrange(myWorld.getMaxX())
            y = random.randrange(myWorld.getMaxY())
        myWorld.addThing(newFish, x, y)

    for i in range(numberOfBears):
        newBear = Bear()
        x = random.randrange(myWorld.getMaxX())
        y = random.randrange(myWorld.getMaxY())
        while not myWorld.emptyLocation(x, y):
            x = random.randrange(myWorld.getMaxX())
            y = random.randrange(myWorld.getMaxY())
        myWorld.addThing(newBear, x, y)

    for i in range(numberOfPlants):
        newPlant = Plant()
        x = random.randrange(myWorld.getMaxX())
        y = random.randrange(myWorld.getMaxY())
        while not myWorld.emptyLocation(x, y):
            x = random.randrange(myWorld.getMaxX())
            y = random.randrange(myWorld.getMaxY())
        myWorld.addThing(newPlant, x, y)

    myWorld.resetDelay()

    for i in range(worldLifeTime):
        myWorld.liveALittle()

    myWorld.outputLog()

    myWorld.freezeWorld()

mainSimulation()