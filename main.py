import threading
import sys
import time
import multiprocessing

import FreeSimpleGUI as sg

import gui
import init
import skala
from reactor import run_game

def reactor():
    pass
def guiwin():
    pass
def SKALAout():
    pass
if __name__ == "__main__":

    multiprocessing.set_start_method('spawn', force=True)
    #parse reactor layout data
    config = init.Config("reactorRBMK.json")
    #pass control rods layout
    THEME="DarkGrey11"
    # sg.theme_previewer()
    sg.theme(THEME)
    sg.theme_global(THEME)

    controlpanel = gui.guipanel(config.get_layout(), config.get_config())
    print("Test")
    skala = skala.SKALA()

    #create the queues
    #gui --> reactor queue gui sends data to the reactor
    g_r_que = multiprocessing.Queue() 

    g = threading.Thread(target=controlpanel.start_control_panel, args=(skala, config, g_r_que))
    s = threading.Thread(target=skala.test, daemon=True)

    g.start()
    print("started gui")
    s.start()
    print("started SKALA")

    print("Waiting for GUI and SKALA ", end="")
    #wait until init and gui is ready
    while not controlpanel.READY and not skala.READY:
        print(".", end="")
        time.sleep(0.05)
    print("\nGUI and SKALA is READY !\nStarting Pygame")

    #any changes made from gui are sent as queue
    # r = multiprocessing.Process(target=reactor.start_reactor, name="reactor")
    # r.start()
    multiprocessing.freeze_support()
    multiprocessing.set_start_method("spawn", force=True)

    game_process = multiprocessing.Process(target=run_game, args=(g_r_que,))
    game_process.start()
    print("started pygame thread")
    print("Game running in separate process. Main process free.")

    #all closes at the same time
    game_process.join()