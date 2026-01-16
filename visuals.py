import pygame

class Trail:
 
    def __init__(self, screen, key, trails) -> None:
        self.speed = 2
        self.pressed = True

        self.screen = screen
        self.key = key
        self.trails = trails

        self.xpos = key.getXPos()
        self.width = key.getWidth()
        self.height = 0
        self.ypos = 380
        
        if key.isWhite():
            self.col = (112, 208, 89)
        else:
            self.col = (89, 113, 208)

    def update(self):
        if self.pressed:
            self.height += self.speed
        else:
            self.ypos -= self.speed


        if not self.key.isPlayed():
            self.pressed = False

        pygame.draw.rect(self.screen, self.col, pygame.Rect(self.xpos, self.ypos - self.height, self.width, self.height))
        
        if self.ypos < 0:
            self.trails.remove(self)
            del self

        

class Key:
    def __init__(self, number, screen, keyboard) -> None:
        whiteNotes = [0,2,4,5,7,9,11]
        self.white =  number % 12 in whiteNotes
        self.screen = screen
        self.number = number
        self.keyboard = keyboard
        if self.white:
            # get board position
            self.height = 70
            self.width = 17
            self.resting = (255,255,255)
            self.pressed = (210, 210, 210)
            self.position = 7 * int((number - 36) / 12) + whiteNotes.index(number % 12)
        else:
            self.height = 50
            self.width = 9
            self.resting = (70,70,70)
            self.pressed = (0, 0, 0)
            self.position = 7 * int((number - 36) / 12) + whiteNotes.index(number % 12 - 1) + 0.5



    def update(self):
        col = ()

        self.posx = self.position * 18

        if not self.white:
            self.posx += 4

        if self.number in self.keyboard.getNotes():
            col = self.pressed
        else:
            col = self.resting

        pygame.draw.rect(self.screen, col, pygame.Rect(self.posx, 380, self.width, self.height))

        

    def isWhite(self):
        return self.white
    
    def getXPos(self):
        return self.posx

    def getWidth(self):
        return self.width
    
    def isPlayed(self):
        return self.number in self.keyboard.getNotes()
    
    def getNumber(self):
        return self.number

class Path:
    def __init__(self, number, screen) -> None:

        self.screen = screen
        self.number = number
            # get board position
        self.height = 450
        self.width = 17
        self.col = (0, 0, 0)

        self.position = number

    def update(self):
        self.posx = self.position * 18
        pygame.draw.rect(self.screen, self.col, pygame.Rect(self.posx, 0, self.width, self.height))