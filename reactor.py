import multiprocessing

def run_game():
    import ursina

    # Game inherits from Entity so Ursina calls its input/update methods
    class Game(ursina.Entity):
        def __init__(self):
            super().__init__()
            self.app = ursina.Ursina(borderless=False)

            # 2D orthographic camera
            ursina.camera.orthographic = True
            ursina.camera.fov = 5          # zoom level (smaller = more zoomed in)
            ursina.camera.position = (0, 0, -10)   # default position

            # Red square
            self.red_square = ursina.Entity(
                model='quad',
                color=ursina.color.red,
                scale=1,
                position=(0, 0)
            )

            ursina.window.color = ursina.color.black

            # Zoom controls
            self.zoom_speed = 0.2
            self.min_zoom = 1
            self.max_zoom = 15

            # Pan controls (drag)
            self.dragging = False
            self.drag_start_pos = (0, 0)

            # Instruction text
            self.instruction_text = ursina.Text(
                text='Zoom: wheel / +/- | Pan: right-drag or arrow keys',
                position=(-0.85, 0.45),
                origin=(-0.5, 0),
                scale=1.5
            )

        def input(self, key):
            # ---- ZOOM ----
            if key == 'scroll up':
                ursina.camera.fov -= self.zoom_speed
            elif key == 'scroll down':
                ursina.camera.fov += self.zoom_speed
            elif key == '+':
                ursina.camera.fov -= self.zoom_speed
            elif key == '-':
                ursina.camera.fov += self.zoom_speed
            ursina.camera.fov = max(self.min_zoom, min(self.max_zoom, ursina.camera.fov))

            # ---- PAN (arrow keys) ----
            pan_speed = 0.5
            if key == 'right arrow':
                ursina.camera.x += pan_speed
            if key == 'left arrow':
                ursina.camera.x -= pan_speed
            if key == 'up arrow':
                ursina.camera.y += pan_speed
            if key == 'down arrow':
                ursina.camera.y -= pan_speed

            # ---- PAN (right mouse drag) ----
            if key == 'right mouse down':
                self.dragging = True
                self.drag_start_pos = (ursina.mouse.x, ursina.mouse.y)
            if key == 'right mouse up':
                self.dragging = False

        def update(self):
            # Handle dragging (panning while right button held)
            if self.dragging and ursina.mouse.right:
                # Convert screen delta to world delta (account for zoom)
                dx = ursina.mouse.x - self.drag_start_pos[0]
                dy = ursina.mouse.y - self.drag_start_pos[1]
                # Scale by camera FOV to keep pan speed independent of zoom
                ursina.camera.x -= dx * (ursina.camera.fov / 5)
                ursina.camera.y -= dy * (ursina.camera.fov / 5)
                self.drag_start_pos = (ursina.mouse.x, ursina.mouse.y)

            # Update UI text
            self.instruction_text.text = f'Zoom: {ursina.camera.fov:.1f} | Camera: ({ursina.camera.x:.1f}, {ursina.camera.y:.1f})'

        def run(self):
            self.app.run()

    game = Game()
    game.run()

if __name__ == '__main__':
    multiprocessing.set_start_method('spawn', force=True)
    game_process = multiprocessing.Process(target=run_game)
    game_process.start()
    print("Game running in separate process. Main process free.")
    game_process.join()   # wait for game to close (remove if you want non‑blocking)