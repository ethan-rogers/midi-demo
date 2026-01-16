import rtmidi
import note
import pygame
from visuals import Trail, Key, Path

class Keyboard:

    def __init__(self, type) -> None:


        pygame.init()
        self.octave = 2
        # create window
        WINDOW_WIDTH = 750 
        WINDOW_HEIGHT = 450
        self.screen = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
        pygame.display.set_caption("MIDI Keyboard")


        self.clock = pygame.time.Clock()
        self.bg = (20, 20, 20)
        self.FPS = 60

        self.notes = {}
        self.playing = []
        self.midiplaying = []
        self.kbplaying = []
        self.type = type

        self.left  = True
        self.right = True

        self.loadNotes()
        self.loadPorts()
        self.loadGraphics()

    def playNote(self, midi):
        


        if midi.isNoteOn():
            try:
                number = midi.getNoteNumber()

                self.midiplaying.append(number)
                self.playing = set(self.midiplaying + self.kbplaying)
                

                for k in self.keys:
                    if k.getNumber() == number:
                        trail = Trail(self.screen, k, self.trails)
                        if k.isWhite():
                            self.trails.insert(0,trail)
                        else:
                            self.trails.append(trail)
                        break
                print(number)
                self.notes[number].play()
            except:
                print("Note out of range")

            
        elif midi.isNoteOff():
            try:
                self.midiplaying.remove(midi.getNoteNumber())
                self.playing = set(self.midiplaying + self.kbplaying)
                if not midi.getNoteNumber() in self.playing:
                    self.notes[midi.getNoteNumber()].stop()
            except:
                print("Note out of range")
        elif midi.isController():
            print('CONTROLLER', midi.getControllerNumber(), midi.getControllerValue())

    def keyboardPiano(self, keys):
        keyboard = [
            pygame.K_a,
            pygame.K_w,
            pygame.K_s,
            pygame.K_e,
            pygame.K_d,
            pygame.K_f,
            pygame.K_t,
            pygame.K_g,
            pygame.K_y,
            pygame.K_h,
            pygame.K_u,
            pygame.K_j,
            pygame.K_k,
            pygame.K_o,
            pygame.K_l,
            pygame.K_p
        ]

        # keyboard
        for n, k in enumerate(keyboard):
            number = n + 36 + 12 * self.octave
            if keys[k] and not number in self.kbplaying:


                self.notes[number].play()
                self.kbplaying.append(number)
                self.playing = set(self.kbplaying + self.midiplaying)
                for k in self.keys:
                    if k.getNumber() == number:
                        trail = Trail(self.screen, k, self.trails)
                        if k.isWhite():
                            self.trails.insert(0,trail)
                        else:
                            self.trails.append(trail)
                        break
            elif number in self.kbplaying and not keys[k]:
                self.kbplaying.remove(number)
                self.playing = set(self.kbplaying + self.midiplaying)
                if not number in self.playing:
                    self.notes[number].stop()
        
        # octaves
        if keys[pygame.K_LEFT] and self.left:
            self.left  = False
            self.octave = max(self.octave - 1, 0)
            for k in self.kbplaying:
                self.notes[k].stop()
            self.kbplaying.clear()
            self.playing = set(self.kbplaying + self.midiplaying)
        elif not keys[pygame.K_LEFT]:
            self.left  = True

        if keys[pygame.K_RIGHT] and self.right:
            self.right  = False
            self.octave = min(self.octave + 1, 5)
            for k in self.kbplaying:
                self.notes[k].stop()
            self.kbplaying.clear()
            self.playing = set(self.kbplaying + self.midiplaying)

        elif not keys[pygame.K_RIGHT]:
            self.right  = True



    def update(self):
        # clear screen
        self.screen.fill(self.bg)

        keys = pygame.key.get_pressed()

        # play keyboard keys
        m = self.midiin.getMessage(5) # some timeout in ms
        if m:
            self.playNote(m)

        self.keyboardPiano(keys)
        
        # load visuals
        for p in self.paths:
            p.update()

        for k in self.keys:
            k.update()

        for t in self.trails.copy():
            t.update()


        # load ports
        if keys[pygame.K_r]:
            self.loadPorts()


        # quit game
        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                pygame.quit()
                break


        if keys[pygame.K_SPACE]:
            self.loadPorts()


        # update display
        pygame.display.update()

        # maintain fps
        self.clock.tick(self.FPS)

    def loadNotes(self, mx = 36, mn = 108):


        for i in range(mx, mn + 1):
            n = (i - 69)
            f = 440 * (2 ** (1/12)) ** n

            self.notes[i] = note.Tone(self.type)
            self.notes[i].loadSound(f)

    def loadPorts(self):
        try:
            for k in self.kbplaying:
                self.notes[k].stop()
            self.kbplaying.clear()
            
            self.playing = set(self.midiplaying + self.kbplaying)

            self.midiin = rtmidi.RtMidiIn()
            ports = range(self.midiin.getPortCount())
            if ports:
                for i in ports:
                    print(self.midiin.getPortName(i))
                print("Opening port 0!") 
                self.midiin.openPort(0)

            else:
                print('NO MIDI INPUT PORTS!')
            
            print("Done loading")
        except:
            print("Error loading ports. retry.")
    
    def loadGraphics(self):
        self.keys = []
        self.trails = []
        self.paths = []
        for pos in range(36, 109):
            k = Key(pos, self.screen, self)
            if k.isWhite():
                self.keys.insert(0, k)
            else:
                self.keys.append(k)

        for i in range(42):
            p = Path(i, self.screen)

            self.paths.append(p)
            

    def getNotes(self):
        return self.playing
    


