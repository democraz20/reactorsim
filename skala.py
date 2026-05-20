import FreeSimpleGUI as sg

import time
import threading

class SKALA:
    def __init__(self):
        self.READY = False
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
        #aboce is skala setup code
        #below is skala loop
        #SKALA is ready
        self.READY = True
        self.skala_output("test print test print")


    def skala_output(self, o: str):
        # window = self.window
        # for i in o:
        #     sg.cprint(i)
        #     time.sleep(0.05)
        print(self.window)
        for i in o:
            self.window.write_event_value(("OUT", "skala"), {
                "text": i,
                "end" : ""
            })
            time.sleep(0.1)
        self.window.write_event_value(("OUT", "skala"), {
            "text": "\n",
        })
        pass