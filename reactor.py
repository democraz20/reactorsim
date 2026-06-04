import multiprocessing
import threading
import math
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
            self.rods_needs_update = False
            self.rod_origin = 0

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
                if item["cmd"] == "create":
                    self.create_reactor(item["data"]["layout"])
                elif item["cmd"] == "update":
                    self.update_config(item["data"]["config"])
                    self.update_reactor(item["data"]["layout"])
                    pass
                    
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

            for r in self.controllable_rods:
                r.text_pos.text = f"y={r.world_y:.2f}"

            #logic
            if self.rods_needs_update and len(self.rods_to_move) != 0:
                for r in self.rods_to_move:
                    rod_entity = r[0]
                    rod_config = r[1]
                    a = 100-rod_config["target_pos"]
                    target_world_pos = self.rod_origin+(abs(a)*self.step)
                    # print(f"rod: {rod_config['id']}, {self.rod_origin}+({rod_config['target_pos']}*{self.step})")
                    print(f"rod: {rod_config['id']} current : {rod_entity.y} target : {target_world_pos}")
                    pass
                pass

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

        def update_config(self, config):
            pass

        def update_reactor(self, layout):
            #needs a retaining layout data
            self.reactor_layout = layout
            self.rods_to_move = []
            lookup = {item["id"]: item for item in self.reactor_layout}
            for r in self.controllable_rods:
                rod = lookup.get(r.id)
                if rod["position"] != rod["target_pos"]:
                    self.rods_to_move.append([r, rod])
                    #r is ursina entity, rod is json reactor_layout
                    self.rods_needs_update = True
                    pass

            pass
            print(self.rods_needs_update)
            print(self.rods_to_move)
            #empty queue after

        def create_reactor(self, layout):
            rod_index = 0
            rod_spacing = 0.1
            rod_pos_offset = 0

            fuel_height = 12
            fuel_spacing = 0.1

            self.controllable_rods = []

            graphite_height = 10
            graphite_height_offset = graphite_height+(graphite_height*fuel_spacing)-fuel_spacing
            boron_height = 8
            boron_height_offset = boron_height+(boron_height*fuel_spacing)-fuel_spacing

            #steps are self.reactor_height /100

            #calculate rod height in advance in consideration of offset
            rod_height = (1*fuel_height) + (fuel_spacing*fuel_height) - fuel_spacing
            self.reactor_height = rod_height
            self.reactor_width = (1*len(layout)) + (rod_spacing*len(layout))
            self.step = round(self.reactor_height/100, 2)
            print(f"step value: {self.step}")
            # self.step = self.reactor_height/100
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
                    parent = Entity(position = (rod_pos_offset, (self.reactor_height/2)-0.5))
                    self.reactor_height_offset = (self.reactor_height/2)-0.5
                    parent.text_pos = Text(
                        parent = parent,
                        text = "Y=0.00",
                        billboard=True,
                        scale=5,
                        color=color.red,
                        origin=(0,0),
                        z=-0.5
                    )
                    parent.id = rod["id"]
                    boron_rod = Entity(
                        parent = parent,
                        model = "quad",
                        color = color.rgb32(33, 33, 33),
                        scale = Vec2(0.5, boron_height_offset), #rod is smaller than reactor
                        position = Vec2(0, 0),
                        z=-0.2
                    )
                    boron_rod.type = "boron"
                    #wireframe outline
                    Entity(
                        parent = boron_rod,
                        model = "wireframe_quad",
                        color = color.rgb32(196, 196, 0),
                        scale = Vec2(1, 1), #rod is smaller than reactor
                        z=-0.3
                    )
                    #graphite rods
                    graphite_rod = Entity(
                        parent = parent,
                        model = "quad",
                        color = color.rgb32(13, 13, 13),
                        # color = color.rgba(13, 13, 13, 0.5),
                        origin = (0, 0.5),
                        scale = Vec2(0.7, graphite_height_offset), #rod is smaller than reactor
                        position = Vec2(0, -(self.reactor_height/2)),
                        z=0.2
                    )
                    graphite_rod.type = "graphite"
                    #wireframe outline
                    Entity(
                        parent = graphite_rod,
                        model = "wireframe_quad",
                        color = color.rgb32(179, 179, 179),
                        origin = (0, 0.5),
                        scale = Vec2(1, 1), #rod is smaller than reactor
                        z=-0.3
                    )
                    #metal rod
                    Entity(
                        parent = parent,
                        model = "quad",
                        color = color.black,
                        origin = (0, -0.5),
                        scale = Vec2(0.1, self.reactor_height+3), #redo this
                        position=Vec2(0, -(self.reactor_height/2)),
                        z=-0.1
                    )
                    #set rod position from save file
                    # parent.y += rod["position"]*self.step
                    parent.step_pos = rod["position"]
                
                    #before rod is manipulated
                    self.rod_origin = parent.y

                    #reset, 100% extracted
                    parent.y += 100*self.step

                    #insert by percent
                    parent.y -= rod["position"]*self.step

                    self.controllable_rods.append(parent)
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