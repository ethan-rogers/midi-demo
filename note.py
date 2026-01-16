import pygame
import math
import numpy

pygame.init()
bits = 16
sample_rate = 44100
pygame.mixer.pre_init(sample_rate, bits)

def sine_x(amp, freq, time):
    return int(round(1.2*amp * math.sin(2 * math.pi * freq * time)))

def sqaure_x(amp, freq, time, width = 0.5):
    
    T = 1/freq

    t = time - T*2 * (time // (T*2))

    if t < T * 2 * width:
        return amp
    else:
        return -amp

def triangle_x(amp, freq, time):
    T = 1/freq

    t = time - T*2 * (time // (T*2))

    if (t < T*2 * 0.25):
        return amp * (t / (T*2 * 0.25))
    elif (t < T*2 * 0.75):
        return amp * (2 * (t - T*2 * 0.25) / (T*2 * 0.5) - 1)
    else:
        return amp * ((t - T*2 * 0.75) / (T*2 * 0.25) - 1)

def sawtooth_x(amp, freq, time):
    T = 1/freq

    t = time - T*2 * (time // (T*2))

    return amp * (t/(T*2))

class Tone:
    def __init__(self, type = "sine") -> None:
        self.func = None
        self.setType(type)

    def setType(self, type):
        types = ["sine", "sqaure", "triangle","sawtooth"]
        funcs = [sine_x, sqaure_x, triangle_x, sawtooth_x]

        if type in types:
            self.func = funcs[types.index(type)]
        elif type >= 0 and type < len(funcs):
            self.func = funcs[type]
        else:
            raise Exception(type + " not supported. Defaulting to sine wave.")



    def loadSound(self, frequency, duration=10, speaker=None):
        """
        Play tone code taken and modified from https://stackoverflow.com/a/16268034
        """


        num_samples = int(round(duration * sample_rate))

        #setup our numpy array to handle 16 bit ints, which is what we set our mixer to expect with "bits" up above
        buf = numpy.zeros((num_samples, 2), dtype = numpy.int16)
        amplitude = 2 ** (bits - 1) - 1

        for s in range(num_samples):
            t = float(s) / sample_rate    # time in seconds

            sine = self.func(amplitude, frequency, t)


            buf[s][0] = sine # left
            buf[s][1] = sine # right
                

        self.sound = pygame.sndarray.make_sound(buf)
        
        self.duration = duration

    def play(self):
        one_sec = 1000 # Milliseconds
        self.sound.play(loops = 1, maxtime=int(self.duration * one_sec))

    def stop(self) -> None:
        self.sound.stop()