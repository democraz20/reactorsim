import multiprocessing
from queue import Empty

PAN_SPEED  = 5.0    # world-units per second (keyboard)
ZOOM_SPEED = 2.0    # fov-units per scroll tick
FOV_MIN    = 2.0    # maximum zoom-in
FOV_MAX    = 40.0   # maximum zoom-out
RESET_POS  = (0, 0, -10)
RESET_FOV  = 10.0

def run_game(g_r_que):
    import ursina
    from ursina import (
        Ursina, Entity, Text,
        camera, color,
        held_keys, application,
        Vec2, Vec3, time,
        window
    )

    class Game(ursina.Entity):

        def __init__(self, queue):
            super().__init__()

            self.queue = queue

            # ── Camera ───────────────────────────────────────────────────────
            camera.orthographic = True
            camera.fov          = RESET_FOV
            camera.position     = Vec3(*RESET_POS)
            camera.rotation     = Vec3(0, 0, 0)

            # ── Scene ────────────────────────────────────────────────────────
            # Red square
            # Entity(
            #     model    = "quad",
            #     color    = color.red,
            #     scale    = Vec3(2, 2, 1),
            #     position = Vec3(0, 0, 0),
            # )

            # HUD
            Text(
                text     = "WASD: pan   Scroll: zoom   R: reset   Q: quit",
                scale    = 0.8,
                origin   = (0, 0),
                position = Vec2(0, -0.46),
                color    = color.light_gray,
            )

            #reactor
            self.reactor_height = 0
            self.reactor_width = 0

        def _request_quit(self):
            #Show the confirmation dialog instead of quitting immediately
            self._quit_dialog.show()

        def _reset(self):
            if self.reactor_height == 0 and self.reactor_width == 0:
                camera.position = Vec3(*RESET_POS)
                camera.fov      = RESET_FOV
            else:
                camera.position = Vec3(self.reactor_width/2, self.reactor_height/2, -10)
                camera.fov = 20

        def update(self):
            #runs every frame
            try:
                item = self.queue.get(block=False)
                self.create_reactor(item["layout"])
            except Empty:
                pass
            dt = time.dt

            # Keyboard pan — speed proportional to fov for consistent feel
            speed = PAN_SPEED * (camera.fov / RESET_FOV)
            dx = dy = 0
            if held_keys["d"] or held_keys["right arrow"]: dx += 1
            if held_keys["a"] or held_keys["left arrow"]:  dx -= 1
            if held_keys["w"] or held_keys["up arrow"]:    dy += 1
            if held_keys["s"] or held_keys["down arrow"]:  dy -= 1
            camera.x += dx * speed * dt
            camera.y += dy * speed * dt

            # Reset
            if held_keys["r"]:
                self._reset()

        # Input events

        def input(self, key):
            if key == "scroll up":
                camera.fov = max(FOV_MIN, camera.fov - ZOOM_SPEED)
            if key == "scroll down":
                camera.fov = min(FOV_MAX, camera.fov + ZOOM_SPEED)

            if key in ("q", "escape"):
                print("request quit")
                self.on_exit()

        def on_exit(self):
            print("trying to exit")
            application.quit()

        def create_reactor(self, layout):
            rod_index = 0
            rod_spacing = 0.1
            rod_pos_offset = 0

            fuel_height = 7
            fuel_spacing = 0.1

            controllable_rods = []
            graphite_height = 7
            boron_height = 4

            #calculate rod height in advance in consideration of offset
            rod_height = (1*fuel_height) + (fuel_spacing*fuel_height) - fuel_spacing
            self.reactor_height = rod_height
            self.reactor_width = (1*len(layout)) + (rod_spacing*len(layout))
            for rod in layout:
                #create fuel
                if rod["type"] == "fuel":
                    fuel_offset = 0
                    for b in range(fuel_height):
                        Entity(
                            model="quad",
                            color = color.rgb32(181, 181, 181),
                            scale = Vec2(1, 1),
                            position = Vec2(rod_pos_offset,fuel_offset)
                        )
                        Entity(
                            model="circle",
                            color = color.rgb32(102, 102, 102),
                            scale = Vec2(0.5, 0.5),
                            position = Vec2(rod_pos_offset,fuel_offset),
                            z=-0.01
                        )
                        fuel_offset += 1 + fuel_spacing
                        pass
                elif rod["type"] == "control":
                    #background
                    Entity(
                        model="quad",
                        color = color.rgb32(87, 87, 87),
                        origin = (0, -0.5),
                        scale = Vec2(1, rod_height),
                        position = Vec2(rod_pos_offset, -0.5), #-0.5 is offset to pull down
                        z=1
                    )
                    #movable rods
                    parent = Entity(position = Vec2(rod_pos_offset, self.reactor_height/2))
                    boron_rod = Entity(
                        parent = parent,
                        model = "quad",
                        color = color.rgb32(33, 33, 33),
                        scale = Vec2(0.5, boron_height), #rod is smaller than reactor
                        position = Vec2(0, -0.5),
                        # depth=-2
                        z=-0.1
                    )
                    #wireframe outline
                    Entity(
                        parent = boron_rod,
                        model = "wireframe_quad",
                        color = color.rgb32(196, 196, 0),
                        scale = Vec2(1, 1), #rod is smaller than reactor
                        # depth=-2
                        z=-0.2
                    )
                    #graphite rods
                    graphite_rod = Entity(
                        parent = parent,
                        model = "quad",
                        color = color.rgb32(13, 13, 13),
                        scale = Vec2(0.7, graphite_height), #rod is smaller than reactor
                        position = Vec2(0, -graphite_height),
                        z=0.1
                    )
                    #wireframe outline
                    Entity(
                        parent = graphite_rod,
                        model = "wireframe_quad",
                        color = color.rgb32(179, 179, 179),
                        scale = Vec2(1, 1), #rod is smaller than reactor
                        # depth=-2
                        z=-0.2
                    )
                    #metal rod
                    Entity(
                        parent = parent,
                        model = "quad",
                        color = color.black,
                        scale = Vec2(0.1, self.reactor_height+3), #redo this
                        position=Vec2(0, -0.5),
                        z=-0.1
                    )
                rod_index += 1
                rod_pos_offset += 1 + rod_spacing
            pass
        

    #Bootstrap
    app = Ursina(title="RBMK", borderless=False)
    game = Game(queue=g_r_que) 

    window.cog_button.enabled = False
    window.exit_button.enabled = False
    
    application.base.win.setCloseRequestEvent("window-close-request")
    application.base.accept("window-close-request", game.on_exit)

    app.run()