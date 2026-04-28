import operator

import FreeSimpleGUI as sg
import tkinter as tk

class guipanel:
    def __init__(self, reactor_layout, reactor_config):
        menu_def = [
            ["File", ["Open", "Save", "Preference", "Exit"]],
            ["Help", ["Documentation"]]
        ]

        self.reactor_layout = reactor_layout
        self.reactor_config = reactor_config
        #populate control rods here
        rods_control = self.rod_control_maker(reactor_layout)

        layout = [
            [sg.Menu(menu_def)],
            [sg.Column([rods_control] ,key="controlrodswrapper", scrollable=True, vertical_scroll_only=False, expand_x=True, expand_y=True)],
            [sg.Column([[sg.Button(chr(9650), key=("ctrl", operator.add), font=("Arial", 20))], 
                        [sg.Button(chr(9660), key=("ctrl", operator.sub), font=("Arial", 20))]])]
        ]

        #column wrapper
        #main layout passed
        self.layout = [
            [sg.Column(layout, scrollable=True, vertical_scroll_only=True, key='colwrapper', expand_x=True, expand_y=True)]
        ]
        self.selected = []
        print(layout)
        return


    def rod_control_maker(self, layout: list):
        # if btnindex < 10:
        #     btnindex = f"0{btnindex}"
        l = []
        for i in layout:
            if i["type"] == "control":
                print(i)
                btnindex = i["id"]
                l.append(
                    sg.Column([
                        [sg.Button(str(btnindex) if btnindex>10 else f"0{btnindex}", key=("ctrlrodbtn", btnindex))],
                    
                        [sg.ProgressBar(100,key=("selsyngauge", btnindex),  orientation="v", size=(10, 20)),
                        sg.Text("-\n-\n-\n-\n-\n-\n-\n-")]
                     ,])
                )
            pass

        return l
        # return [
        #     [sg.Button(str(btnindex) if btnindex>10 else f"0{btnindex}", key=("ctrlrodbtn", btnindex))],
        #     [
        #         sg.ProgressBar(100,key=("selsyngauge", btnindex),  orientation="v", size=(10, 20)),
        #         sg.Text("-\n-\n-\n-\n-\n-\n-\n-")
        #      ],
        # ]


    # control_rods_select = [
    #     [sg.Button("01-01", key='test', size=(5,2)), sg.Button("02-02")],
    #     [sg.ProgressBar(100,key="p", orientation="v", size=(10, 20))]
    #     ]

    def start_control_panel(self):
        # sg.set_options(element_padding=(0,0))

        print(self.layout)
        window = sg.Window("RBMK control panel", self.layout, resizable=True, finalize=True)
        window.bind("<Configure>", "-window-resized-")

        #populate square buttons
        BTNSIZE = 40
        for i in filter(lambda i: i["type"] == "control", self.reactor_layout):
            btn = window[("ctrlrodbtn", i["id"])].Widget
            img = tk.PhotoImage(width=1, height=1)
            btn.config(image=img, compound="center", width=BTNSIZE, height=BTNSIZE)
            btn._img = img
        btn = window["ctrlup"].Widget
        img = tk.PhotoImage(width=1, height=1)
        btn.config(image=img, compound="center", width=BTNSIZE, height=BTNSIZE)
        btn._img = img
        btn = window["ctrldown"].Widget
        img = tk.PhotoImage(width=1, height=1)
        btn.config(image=img, compound="center", width=BTNSIZE, height=BTNSIZE)
        btn._img = img

        while True:
            event, values = window.read()

            if event == sg.WIN_CLOSED or event == "Exit":
                break
            if event == "-window-resized-":
                new_size = window.size
                # print(f"Window was resized to: {new_size}")
                window["controlrodswrapper"].set_size((window.size[0]-50, 210))
                # window.refresh()
            if event[0] == "ctrlrodbtn":
                if event[1] not in self.selected and len(self.selected) < self.reactor_config["max_select"]:
                    self.selected.append(event[1])
                    print(f"Selected control rods: {self.selected}")
                    #update color
                    window[event].update(button_color=("black", "yellow"))
                elif event[1] in self.selected:
                    self.selected.remove(event[1])
                    print(f"Selected control rods: {self.selected}")
                    window[event].update(button_color=sg.theme_button_color())
                pass
            if event[0] == "ctrl":
                # v = event[1](original_value, 10)
                #i will regret this later
                pass

            # if event == "Configure":
            #     window["colwrapper"].Widget.configure(
            #         width=window.size[0],
            #         height=window.size[1]
            #     )
            #     window["controlrodswrapper"].Widget.configure(
            #         width=window.size[0],
            #         height=window.size[1]
            #     )
        window.close()
        pass


