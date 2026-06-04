from ursina import *

app = Ursina()

STEP_VALUE = 0.2
SPEED = 1.0  # world units per second

class StepEntity(Entity):
    def __init__(self, steps_pos, steps_target, **kwargs):
        self.current_steps = steps_pos
        self.target_steps  = steps_target

        # Derive world position from steps — entity only knows these three things
        world_x = self.current_steps * STEP_VALUE
        super().__init__(position=(world_x, 0, 0), **kwargs)

    @property
    def reached_target(self):
        return self.current_steps == self.target_steps


def move_all(entities, dt):
    """
    Move every entity toward its steps-target at SPEED world-units/s.
    Each entity stops independently once it reaches its target.
    """
    world_delta = SPEED * dt                          # distance to cover this frame

    for e in entities:
        if e.reached_target:
            continue

        # Direction in steps space (+1 or -1)
        direction = 1 if e.target_steps > e.current_steps else -1

        # How far (in world units) we still need to travel
        remaining = abs(e.target_steps - e.current_steps) * STEP_VALUE

        # Don't overshoot
        move_amount = min(world_delta, remaining)

        # Apply world movement
        e.x += direction * move_amount

        # Keep current_steps in sync with world position
        e.current_steps = e.x / STEP_VALUE

        # Snap to target if close enough (float safety)
        if abs(e.current_steps - e.target_steps) < 1e-6:
            e.current_steps = e.target_steps
            e.x = e.target_steps * STEP_VALUE


# ── Demo setup 

entities = [
    StepEntity(steps_pos=0,  steps_target=10, model='cube', color=color.red,    scale=0.15),
    StepEntity(steps_pos=2,  steps_target=7,  model='cube', color=color.green,  scale=0.15, y=0.2),
    StepEntity(steps_pos=-3, steps_target=5,  model='cube', color=color.azure,  scale=0.15, y=0.4),
    StepEntity(steps_pos=5,  steps_target=1,  model='cube', color=color.yellow, scale=0.15, y=0.6),
]

def update():
    move_all(entities, time.dt)

    # Debug print
    for i, e in enumerate(entities):
        status = "DONE" if e.reached_target else f"→ {e.target_steps}"
        print(f"[{i}] steps={e.current_steps:.2f}  world_x={e.x:.3f}  {status}", end="   ")
    print()

EditorCamera()
app.run()