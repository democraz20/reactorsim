import FreeSimpleGUI as sg

# Alias for convenience
cprint = sg.cprint

# 1. Define the layout
layout = [
    [sg.Output(size=(60, 10), key='-OUTPUT-')],  # The output area
    [sg.Button('Print Colored Text'), sg.Button('Exit')]
]

# 2. Create the window
window = sg.Window('Colored Output Example', layout, finalize=True)

# 3. MAKE THE OUTPUT ELEMENT READ-ONLY
#    Bind the "<Key>" event to a function that immediately "breaks",
#    preventing any key presses from modifying the text.
window['-OUTPUT-'].Widget.bind("<Key>", lambda e: "break")

# 4. Event loop
while True:
    event, values = window.read()
    
    if event in (sg.WIN_CLOSED, 'Exit'):
        break
        
    elif event == 'Print Colored Text':
        # Print in various colors
        cprint('This is white text on a green background', c='white on green')
        cprint('This is red text on a yellow background', c='red on yellow')
        cprint('This is just blue text', text_color='blue')

window.close()