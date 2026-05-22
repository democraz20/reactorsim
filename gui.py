import FreeSimpleGUI as sg

import tkinter as tk

import time
import multiprocessing

class guipanel:
    def __init__(self, reactor_layout, reactor_config):

        self.READY = False
        menu_def = [
            ["File", ["Open", "Save", "Preference", "Exit"]],
            ["Help", ["Documentation"]],
        ]
        self.reactor_layout = reactor_layout
        self.reactor_config = reactor_config
        # populate control rods here
        rods_control = self.rod_control_maker(reactor_layout)
        # one day this will be cleaned up
        
        left1 = [
                sg.Column(
                    [rods_control],
                    key="controlrodswrapper",
                    scrollable=True,
                    vertical_scroll_only=False,
                    expand_x=True,
                    expand_y=True,
                )
            ]
        left2 = [
                # sg.Column(
                #     [
                # [
                sg.Frame(
                    "RR",
                    [
                        [
                            sg.Column(
                                [
                                    [
                                        sg.Button(
                                            chr(9650),
                                            key=("update", "ctrl", "extract"),
                                            font=("Arial", 20),
                                        )
                                    ],
                                    [
                                        sg.Button(
                                            chr(9660),
                                            key=("update", "ctrl", "insert"),
                                            font=("Arial", 20),
                                        )
                                    ],
                                ]
                            ),
                            sg.Slider(
                                (1, 5),
                                orientation="v",
                                size=(5, 20),
                                key="adjustctrlslider",
                                expand_y=True,
                                disable_number_display=True,
                                pad=((0, 5), (5, 5)),
                            ),
                            sg.Text("- 5\n-\n- 4\n-\n- 3\n-\n- 2\n-\n- 1"),
                        ]
                    ],
                ),
                # ],
                # [
                sg.Frame(
                    "MCP",
                    [
                        [
                            sg.Column(
                                [
                                    [
                                        sg.Button(
                                            chr(9650),
                                            key=("update", "MCP", "increase", "L"),
                                            font=("Arial", 20),
                                            pad=(5, (7, 5)),
                                        )
                                    ],
                                    [
                                        sg.Button(
                                            chr(9660),
                                            key=("update", "MCP", "decrease", "L"), #operation before sides
                                            #because operation code is more complex
                                            font=("Arial", 20),
                                        )
                                    ],
                                ],
                            ),
                            sg.StatusBar(
                                reactor_config["coolant"]["MCP"]["L"],
                                key=("MCP", "L", "count"),
                                font=("Arial", 20),
                                size=(2, 1),
                                justification="right",
                            ),
                            sg.StatusBar(
                                reactor_config["coolant"]["MCP"]["R"],
                                key=("MCP", "R", "count"),
                                font=("Arialq", 20),
                                size=(2, 1),
                                justification="right",
                            ),
                            sg.Column(
                                [
                                    [
                                        sg.Button(
                                            chr(9650),
                                            key=("update", "MCP", "increase", "R"),
                                            font=("Arial", 20),
                                        )
                                    ],
                                    [
                                        sg.Button(
                                            chr(9660),
                                            key=("update", "MCP", "decrease", "R"),
                                            font=("Arial", 20),
                                        )
                                    ],
                                ],
                            ),
                        ]
                    ],
                ),
                # ],
                #     ]
                # )
            ]
        leftcol = sg.Column([left1,left2])
        rightcol = sg.Column(
            # [[sg.Output(size=(60, 10), key="SKALAout", expand_x=True, expand_y=True, reroute_stdout=False)]]
            [
                [
                    sg.Multiline(
                        size=(60, 10),
                        key="SKALAout",
                        expand_x=True,
                        expand_y=True,
                        autoscroll=True,
                        reroute_stdout=False,
                        font=("Consolas", 12)
                    )
                ]
            ]
        )
        # leftcol = [sg.Column([left1, left2])]
        # layout = [
        #     [sg.Menu(menu_def)],
        #     left1,
        #     left2
        # ]
        layout = [
            [sg.Menu(menu_def)],
            [
                sg.Pane([leftcol, rightcol],
                    orientation="horizontal",
                    key="panewrapper"
                    # size=(90, 20),
                )
            ],
        ]
        # column wrapper

        # main layout passed

        # self.layout = [
        #     [
        #         sg.Column(
        #             layout,
        #             scrollable=True,
        #             vertical_scroll_only=False,
        #             key="colwrapper",
        #             expand_x=True,
        #             expand_y=True,
        #         )
        #     ]
        # ]
        self.layout = layout

        self.selected: list[int] = []

        print(layout)

        return

    def rod_control_maker(self, layout: list):
        
        #rod game is x% inserted
        #press up, target gauge goes down meaning less % of rod is inserted
        #press down, target gauge goes up meaning more % of rod is inserted

        # if btnindex < 10:
        #     btnindex = f"0{btnindex}"
        l = []
        for i in layout:
            if i["type"] == "control":
                # adds target gauge
                # i["target"] = 100  # all rods are start fully inserted
                print(i)
                btnindex = i["id"]
                l.append(
                    sg.Column(
                        [
                            [
                                sg.Button(
                                    str(btnindex) if btnindex > 10 else f"0{btnindex}",
                                    key=("ctrlrodbtn", btnindex),
                                    pad=((5, 5), (5, 1)),
                                )
                            ],
                            [
                                sg.ProgressBar(
                                    100,
                                    key=("targetgauge", btnindex),
                                    orientation="v",
                                    size=(10, 5),
                                    pad=((5, 1), (5, 5)),
                                ),
                                sg.ProgressBar(
                                    100,
                                    key=("selsyngauge", btnindex),
                                    orientation="v",
                                    size=(10, 20),
                                    pad=((2, 1), (5, 5)),
                                ),
                                sg.Text(
                                    "- 100\n-\n-\n-\n-\n-\n-\n- 0", pad=(0, (5, 5))
                                ),
                            ],
                        ]
                    )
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

    def start_control_panel(self, skala, init, g_r_que: multiprocessing.Queue):
        window = sg.Window(
            "RBMK control panel", self.layout, resizable=True, finalize=True
        )

        #give skala the window
        skala.set_window(window)
        sg.cprint_set_output_destination(window, "SKALAout")
        # sg.set_options(element_padding=(0,0))
        # skala.SKALA.set_window = window
        # print(self.layout)

        window.set_size((800,600))
        window.bind("<Configure>", "-window-resized-")
        window["SKALAout"].Widget.bind("<Key>", lambda e: "break")
        # in-function setups  
        # populate square buttons

        BTNSIZE = 60
        btnr = [
            ("ctrlrodbtn", i["id"])
            for i in self.reactor_layout
            if i["type"] == "control"
        ]
        # btnr.append([("ctrl", "insert"), ("ctrl", "extract"), ("MCP", "increase"), ("MCP", "decrease")])
        btnr[0:0] = [
            ("update", "ctrl", "insert"),
            ("update", "ctrl", "extract"),
            ("update", "MCP", "increase", "L"),
            ("update", "MCP", "decrease", "L"),
            ("update", "MCP", "increase", "R"),
            ("update", "MCP", "decrease", "R"),
        ]
        # print(btnr)
        for i in btnr:
            btn = window[i].Widget
            img = tk.PhotoImage(width=1, height=1)
            btn.config(image=img, compound="center", width=BTNSIZE, height=BTNSIZE)
            btn._img = img

        # for i in filter(lambda i: i["type"] == "control", self.reactor_layout):
        #     btn = window[("ctrlrodbtn", i["id"])].Widget
        #     img = tk.PhotoImage(width=1, height=1)
        #     btn.config(image=img, compound="center", width=BTNSIZE, height=BTNSIZE)
        #     btn._img = img
        # btn = window[("ctrl", "insert")].Widget
        # img = tk.PhotoImage(width=1, height=1)
        # btn.config(image=img, compound="center", width=BTNSIZE, height=BTNSIZE)
        # btn._img = img
        # btn = window[("ctrl", "extract")].Widget
        # img = tk.PhotoImage(width=1, height=1)
        # btn.config(image=img, compound="center", width=BTNSIZE, height=BTNSIZE)
        # btn._img = img

        #setup layout according to save file
        for i in filter(lambda i: i["type"] == "control", self.reactor_layout):
            window[("targetgauge", i["id"])].update(i["target_pos"])
            window[("selsyngauge", i["id"])].update(i["position"])




        #window is ready
        self.READY = True
        g_r_que.put(
            {
                "cmd": "create",
                "data": {"layout": self.reactor_layout, "config": self.reactor_config},
            }
        )

        while True:
            ################################
            # any events are noted and sent as queue to reactor
            ################################
            event, values = window.read()

            if event == sg.WIN_CLOSED or event == "Exit":
                break
            elif event == "-window-resized-":
                # new_size = window.size
                # print(f"Window was resized to: {new_sizeeeeee}")
                # window["controlrodswrapper"].set_size(((window.size[0] - 50) / 2, 250))
                window["panewrapper"].set_size((window.size[0], window.size[1]-50))
                # window["colwrapper"].set_size((window.size[0]-50, window.size[1]-50))

                # window.refresh()
            elif event[0] == "ctrlrodbtn":
                if (
                    event[1] not in self.selected
                    and len(self.selected) < self.reactor_config["control_rods"]["max_select"]
                ):
                    self.selected.append(event[1])
                    print(f"Selected control rods: {self.selected}")
                    # update color
                    window[event].update(button_color=("black", "yellow"))
                elif event[1] in self.selected:
                    self.selected.remove(event[1])
                    print(f"Selected control rods: {self.selected}")
                    window[event].update(button_color=sg.theme_button_color())

            elif event[0] == "update": #call update to reactor each time
                if event[1] == "ctrl":
                    for i in self.selected:
                        if self.reactor_layout[i - 1]["type"] == "control":
                            # print(self.reactor_layout[i-1])
                            if event[2] == "insert":  # change this
                                self.reactor_layout[i - 1]["target_pos"] = (
                                    self.reactor_layout[i - 1].get("target_pos", 0)
                                    + values["adjustctrlslider"]
                                )

                                if self.reactor_layout[i - 1]["target_pos"] > 100:
                                    self.reactor_layout[i - 1]["target_pos"] = 100

                            elif event[2] == "extract":
                                self.reactor_layout[i - 1]["target_pos"] = (
                                    self.reactor_layout[i - 1].get("target_pos", 0)
                                    - values["adjustctrlslider"]
                                )

                                if self.reactor_layout[i - 1]["target_pos"] < 0:
                                    self.reactor_layout[i - 1]["target_pos"] = 0

                            # print(f"Control rod {i} position: {self.reactor_layout[i-1]['position']}")

                            # update gauge

                            window[("targetgauge", i)].update(
                                self.reactor_layout[i - 1]["target_pos"]
                            )

                            pass
                    # v = event[1](original_value, 10)
                    # i will regret this later

                elif event[1] == "MCP":
                    if event[2] == "increase":
                        if event[3] == "L" and self.reactor_config["coolant"]["MCP"]["L"] != self.reactor_config["coolant"]["MCP"]["max"]:
                            self.reactor_config["coolant"]["MCP"]["L"] += 1
                            pass
                        elif event[3] == "R" and self.reactor_config["coolant"]["MCP"]["R"] != self.reactor_config["coolant"]["MCP"]["max"]:
                            self.reactor_config["coolant"]["MCP"]["R"] += 1
                            pass
                    elif event[2] == "decrease":
                        if event[3] == "L" and self.reactor_config["coolant"]["MCP"]["L"] != 1:
                            self.reactor_config["coolant"]["MCP"]["L"] -= 1
                            pass
                        elif event[3] == "R" and self.reactor_config["coolant"]["MCP"]["R"] != 1:
                            self.reactor_config["coolant"]["MCP"]["R"] -= 1
                            pass
                    #update 2 gauges
                    window[("MCP", "L", "count")].update(self.reactor_config["coolant"]["MCP"]["L"])
                    window[("MCP", "R", "count")].update(self.reactor_config["coolant"]["MCP"]["R"])
                    #update element
                    pass
                #update after clauses are done make sure there's no early returns
                #gui send to reactor -> reactor sends to skala -> skala sends back updates to gui
                #send update
                g_r_que.put(
                    {
                        "cmd": "update",
                        "data": {"layout": self.reactor_layout, "config": self.reactor_config},
                    }
                )


            #might rehaul any events that made changes to config baked in the events structure
            #printing to output
            elif event[0] == "OUT":
                d=values[event]
                sg.cprint(
                    d["text"],
                    text_color=d.get("text_color"),
                    background_color=d.get("background_color"),
                    colors=d.get("colors"),
                    end=d.get("end", "\n"),
                    # cprint_key="SKALAout",
                    window=window,
                )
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
