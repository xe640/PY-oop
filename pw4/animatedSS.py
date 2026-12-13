import turtle
import math

class SolarSystem:
    def __init__(self, width, height):
        self.__theSun : Sun | None = None
        
        self.__ssTurtle = turtle.Turtle()
        self.__ssTurtle.hideturtle()
        self.__ssScreen = turtle.Screen()
        self.__ssScreen.setworldcoordinates(-width/2.0, -height/2.0,
                                             width/2.0, height/2.0)

    def addSun(self, aSun):
        self.__theSun = aSun

    def addPlanet(self, aPlanet):
        if self.__theSun is None:
            print("error adding planet, there is no sun!")
            pass
        else:
            sun : Sun = self.__theSun

            sun.addPlanet(aPlanet)

    def showPlanets(self):
        if self.__theSun is None:
            pass
        else:
            sun : Sun = self.__theSun
            sorted = sun.getChildren().copy()
            sorted.sort(key= lambda planet: planet.getDist(), reverse=True)
            for aPlanet in sorted:
                print("Planet: " + str(aPlanet))
            print("Sun: " + str(sun))
            
    def movePlanets(self):
        if self.__theSun is None:
            pass
        else:
            G = .001
            dt = .0001

            sun : Sun = self.__theSun

            sun.updateChildren(dt, G, [sun])


    def freeze(self):
        self.__ssScreen.exitonclick() 

class CelestialBody:
    def __init__(self, iName : str, iRad, iM):
        self.__name = iName
        self._radius = iRad
        self._mass = iM

        self.__planets : list[Planet] = []

        self._x = 0
        self._y = 0

    def getMass(self):
        return self._mass

    def getXPos(self):
        return self._x

    def getYPos(self):
        return self._y

    def addPlanet(self, aPlanet):
        self.__planets.append(aPlanet)

    def updateChildren(self, deltaTime, G, previousBodies):
        for p in self.__planets:
            p.Update(deltaTime, G, previousBodies.copy())

    def __str__(self):
        return self.__name

    def getChildren(self):
        return self.__planets

class Sun(CelestialBody):
    def __init__(self, iName, iRad, iM, iTemp):
       super().__init__(iName, iRad, iM)
       self.__temp = iTemp

       self.__sTurtle = turtle.Turtle()
       self.__sTurtle.shape("circle")
       self.__sTurtle.color("yellow")


class Planet(CelestialBody):
    def __init__(self, iName, iRad, iM, iDist, iVx, iVy, iC,):
        super().__init__(iName, iRad, iM)
        self._distance = iDist
        self.__velX = iVx
        self.__velY = iVy 

        self._x = self._distance
        self.__color = iC

        self._pTurtle = turtle.Turtle()

        self._pTurtle.color(self.__color)
        self._pTurtle.shape("circle")
        self._pTurtle.speed(0)

        self._pTurtle.up()
        self._pTurtle.goto(self._x,self._y)
        self._pTurtle.down()
        self._pTurtle.shapesize(iRad * 0.01, iRad * 0.01)


    def Update(self, deltaTime, G, previousBodies : list[CelestialBody]): #move the update to the planet to avoid duplicating code for the moon class
        self._x += self.__velX * deltaTime
        self._y += self.__velY * deltaTime
        self._pTurtle.goto(self._x, self._y)

        accX = 0.0
        accY = 0.0

        for gc in previousBodies:
            rX = gc.getXPos() - self._x
            rY = gc.getYPos() - self._y
            
            r = math.sqrt(rX**2 + rY**2)

            accX += G * gc.getMass() * self._mass * rX/r**3
            accY += G * gc.getMass() * self._mass * rY/r**3

            self.__velX += accX * deltaTime
            self.__velY += accY * deltaTime

        previousBodies.append(self)

        self.updateChildren(deltaTime, G, previousBodies)

    def getXVel(self):
        return self.__velX

    def getYVel(self):
        return self.__velY

    def setXVel(self, newVx):
        self.__velX = newVx

    def setYVel(self, newVy):
        self.__velY = newVy 

    def getDist(self):
        return self._distance

class Moon(Planet):
    def addToPlanet(self, planet : Planet):
        planet.addPlanet(self)
        self._pTurtle.penup()
        self._x = planet.getXPos() + self._distance
        self._pTurtle.goto(self._x, self._y)
        self._pTurtle.pendown()

def createSSandAnimate():
   ss = SolarSystem(2, 2)

   sun = Sun("Sun", 5000, 10, 5800)
   ss.addSun(sun)

   m = Planet("Mercury", 19.5, 1000, .25, 0, 6, "blue")
   ss.addPlanet(m)

   earth = Planet("Earth", 47.5, 5000, 0.3, 0, 12.0, "green")
   ss.addPlanet(earth)

   m = Moon("Moon", 12.5, 300, 0.04, 0, 200.0, "gray")
   m.addToPlanet(earth)

   m = Planet("Mars", 50, 9000, 0.5, 0, 15, "red")
   ss.addPlanet(m)

   m = Planet("Jupiter", 100, 49000, 0.7, 0, 16, "black")
   ss.addPlanet(m)

   ss.showPlanets()

   numTimePeriods = 2000
   for aMove in range(numTimePeriods):
        ss.movePlanets()

   ss.freeze()

createSSandAnimate()