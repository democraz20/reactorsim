import FreeSimpleGUI as sg

import time
import threading

class SKALA:
    def __init__(self):
        self.window = None
        pass

    def set_window(self, Window):
        self.window = Window
    
    def test(self):
        #do some init code before this
        time.sleep(1)
        while self.window is None:
            time.sleep(0.1)
            if self.window is not None:
                break
            pass
        print("window is not None")
        self.skala_output("test print test print\n")


    def skala_output(self, o: str):
        # window = self.window
        # for i in o:
        #     sg.cprint(i)
        #     time.sleep(0.05)
        print(self.window)
        self.window.write_event_value(("OUT", "skala"), {
            "text": o,
            "colors": "black on red",
        })
        print("printed")
        pass