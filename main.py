from ursina import *
app = Ursina()

player = Entity(model="cube", scale=(1,1,1), color=color.red, position=(0,1,0))
ground = Entity(model="cube", scale=(35,1,35), position=(0,-0.5,0), texture="dirtb.jpg", texture_scale=(10,10), collider='box')

camera.parent = player
camera.position = (0,2,-5)
camera.rotation = (0,0,0)

mouse.locked = True
velocity_y = 0

def update():
    global velocity_y
    player.rotation_y += mouse.velocity[0] * 20
    camera.rotation_x -= mouse.velocity[1] * 15

    if held_keys['w']:
        player.position += player.forward * 0.1
    if held_keys['s']:
        player.position += player.back * 0.1
    if held_keys['a']:
        player.position += player.left * 0.1
    if held_keys['d']:
        player.position += player.right * 0.1

    if held_keys['space'] and player.y <= 1:
        velocity_y = 0.2
        
    player.y += velocity_y
    
    if player.y > 1:
        velocity_y -= 0.03
    else:
        player.y = 1
        velocity_y = 0

app.run()