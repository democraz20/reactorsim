import threading
import sys

import pygame
import FreeSimpleGUI as sg

import gui
import init

def reactor():
    pass
def guiwin():
    pass
def SKALAout():
    pass
if __name__ == "__main__":

    #parse reactor layout data
    reactor = init.Reactor("reactorRBMK.json")
    #pass control rods layout
    THEME="DarkGrey11"
    # sg.theme_previewer()
    sg.theme(THEME)
    sg.theme_global(THEME)

    controlpanel = gui.guipanel(reactor.get_layout(), reactor.get_config())
    print("starting thread")
    g = threading.Thread(target=controlpanel.start_control_panel())
    g.start()