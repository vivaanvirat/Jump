# pip install raylib
import asyncio
import math
import pyray as rl
import threading
import pygame
import random


cubes = []

for i in range(-4, 5):
    for j in range(-4, 5):
        if i == 0 and j == 0:
            continue
        pos = [i , 1 , j]
        cubes.append(pos)
colors =[rl.GREEN,rl.YELLOW,rl.BLUE,rl.PINK]
colors = [
    rl.Color(0, 228, 48, 128),    # GREEN
    rl.Color(253, 249, 0, 128),   # YELLOW
    rl.Color(0, 121, 241, 128),   # BLUE
    rl.Color(255, 109, 194, 128), # PINK
]
print(cubes)
print(len(cubes))
cubescopy = cubes.copy()
global time
frame = 0
# ---------- engine bits ----------

class Player:
    def __init__(self):
        self.pos = rl.Vector3(0, 0, 0)
        self.vel = rl.Vector3(0, 0, 0)
        self.yaw = 0.0
        self.pitch = 0.0
        self.on_ground = True

        self.eye_height = 1.7
        self.move_speed = 8.0
        self.jump_speed = 8.0
        self.gravity    = 22.0
        self.frame =0
        self.win = False
        self.playing = True
        self.wintime = 0
        self.losttime = 0
        self.cubes = 9
        self.lastrm = 0
        self.end = 9
def reset():
    pass

class Game:
    def __init__(self):
        self.start = True
        self.playing = False
        self.option = False


def make_camera():
    c = rl.Camera3D()
    c.up = rl.Vector3(0, 1, 0)
    c.fovy = 70
    c.projection = rl.CAMERA_PERSPECTIVE
    return c

def ground_at(x,z):
    y = 0
    for i in cubes:
        if i[0] > x -0.5 and i[0] < x+0.5:
            if i[2] >= z-0.5 and i[2] <= z+0.5:
                y=1
    return y
# ---------- game loop ----------

async def main():
    pygame.mixer.init()
    pygame.mixer.music.load("song.ogg")
    pygame.mixer.music.set_volume(0.25)
    pygame.mixer.music.play(-1)
    rl.init_window(1280, 720, "mini 3d engine")
    rl.set_target_fps(60)
    #rl.disable_cursor()

    player = Player()
    game = Game()
    cam = make_camera()

    SENS = 0.003
    player.pos.y = 0
    rl.init_audio_device()
    #music = rl.load_music_stream("song.ogg")
    intro = rl.load_sound("intro.ogg")
    #rl.set_music_volume(music, 0.33)
    #rl.play_music_stream(music)
    rl.play_sound(intro)

    while not rl.window_should_close():
        dt = rl.get_frame_time()
        player.frame += dt
        dt = min(dt, 1 / 30)          # clamp big hitches

        if game.option:
            rl.begin_drawing()
            rl.clear_background(rl.SKYBLUE)
            rl.draw_text('Cubes per turn', 50,50,50,rl.RED)
            mouse_pos = rl.get_mouse_position()
            for i in range(1,10):
                if i == player.cubes:
                    rl.draw_rectangle(i * 75, 100, 50, 50, rl.RED)
                    rl.draw_text(str(i), i * 75, 100, 20, rl.GREEN)
                else:
                    rl.draw_rectangle(i*75,100,50,50,rl.GREEN)
                    rl.draw_text(str(i),i*75,100,20,rl.RED)
                if mouse_pos.x -50< i*75 and mouse_pos.x +25> i*75 and mouse_pos.y<150 and mouse_pos.y>100:
                    rl.draw_rectangle(i * 75, 100, 50, 50, rl.YELLOW)
                    rl.draw_text(str(i), i * 75, 100, 20, rl.GREEN)
                    if rl.is_mouse_button_pressed(rl.MOUSE_BUTTON_LEFT):
                        player.cubes = i

            rl.draw_text('Cubes to end', 50, 200, 50, rl.RED)
            for i in range(1,10):
                if i*2 == player.end:
                    rl.draw_rectangle(i * 75, 250, 50, 50, rl.RED)
                    rl.draw_text(str(i*2), i * 75, 250, 20, rl.GREEN)
                else:
                    rl.draw_rectangle(i*75,250,50,50,rl.GREEN)
                    rl.draw_text(str(i*2),i*75,250,20,rl.RED)
                if mouse_pos.x -50< i*75 and mouse_pos.x +25> i*75 and mouse_pos.y<300 and mouse_pos.y>250:
                    rl.draw_rectangle(i * 75, 250, 50, 50, rl.YELLOW)
                    rl.draw_text(str(i*2), i * 75, 250, 20, rl.GREEN)
                    if rl.is_mouse_button_pressed(rl.MOUSE_BUTTON_LEFT):
                        player.end = i*2
            
            rl.draw_rectangle(100,600,200,75,rl.YELLOW)
            rl.draw_text("Back",100,600,50,rl.RED)
            if mouse_pos.x>100 and mouse_pos.x<300 and mouse_pos.y>600 and mouse_pos.y < 675:
                rl.draw_rectangle(100, 600, 200, 75, rl.BLUE)
                rl.draw_text("Back", 100, 600, 50, rl.RED)
                if rl.is_mouse_button_pressed(rl.MOUSE_BUTTON_LEFT):
                    game.option=False
                    game.start=True

            rl.end_drawing()

        if game.start:
            rl.begin_drawing()
            rl.clear_background(rl.SKYBLUE)
            rl.draw_text("Make sure the computer\n doesn't find you\n and return a 404", 1000,50,20,rl.RED)
            rl.draw_rectangle(0,50,900,200,rl.GREEN)
            rl.draw_text("Play", 500,50, 150,rl.RED)
            rl.draw_rectangle(0, 260, 600, 100, rl.GREEN)
            rl.draw_text("Options", 250, 275, 75, rl.RED)
            mouse_pos = rl.get_mouse_position()
            if mouse_pos.x > 0 and mouse_pos.x < 900:
                if mouse_pos.y > 50 and mouse_pos.y < 250:
                    rl.draw_rectangle(0,50,900,200,rl.RED)
                    rl.draw_text("Play", 500, 50, 150, rl.BLUE)
                    if rl.is_mouse_button_pressed(rl.MOUSE_BUTTON_LEFT):
                        game.start = False
                        game.playing = True
                        player = Player()
                        player.pos = rl.Vector3(0, 0, 0)
                        player.vel = rl.Vector3(0, 0, 0)
                        player.yaw = 0.0
                        player.pitch = 0.0
                        player.on_ground = True

                        player.eye_height = 1.7
                        player.move_speed = 8.0
                        player.jump_speed = 8.0
                        player.gravity = 22.0
                        player.frame = 0
                        player.win = False
                        player.wintime = 0
                        player.playing = True
                        player.losttime = 0
                        for i in cubes:
                            cubes.pop()
                        for i in range(-4, 5):
                            for j in range(-4, 5):
                                if i == 0 and j == 0:
                                    continue
                                pos = [i, 1, j]
                                cubes.append(pos)
                        rl.disable_cursor()
            if mouse_pos.x > 0 and mouse_pos.x < 600:
                if mouse_pos.y > 260 and mouse_pos.y < 360:
                    rl.draw_rectangle(0, 260, 600, 100, rl.RED)
                    rl.draw_text("Options", 250, 275, 75, rl.GREEN)
                    if rl.is_mouse_button_pressed(rl.MOUSE_BUTTON_LEFT):
                        game.start=False
                        game.option = True
            rl.draw_circle(int(mouse_pos.x), int(mouse_pos.y), 5, rl.WHITE)
            rl.end_drawing()

        if game.playing:
            # ----- mouse look -----
            md = rl.get_mouse_delta()
            mdx = max(-50, min(50, md.x))  # clamp to avoid cursor-lock snap
            mdy = max(-50, min(50, md.y))
            player.yaw   += mdx * SENS
            player.pitch -= mdy * SENS
            player.pitch  = max(-math.pi / 2 + 0.01,
                                min( math.pi / 2 - 0.01, player.pitch))

            # ----- movement basis -----
            fwd   = rl.Vector3( math.sin(player.yaw), 0, -math.cos(player.yaw))
            right = rl.Vector3( math.cos(player.yaw), 0,  math.sin(player.yaw))

            wish = rl.Vector3(0, 0, 0)
            if rl.is_key_down(rl.KEY_W): wish.x += fwd.x;   wish.z += fwd.z
            if rl.is_key_down(rl.KEY_S): wish.x -= fwd.x;   wish.z -= fwd.z
            if rl.is_key_down(rl.KEY_D): wish.x += right.x; wish.z += right.z
            if rl.is_key_down(rl.KEY_A): wish.x -= right.x; wish.z -= right.z

            length = math.hypot(wish.x, wish.z)
            if length > 0:
                wish.x /= length
                wish.z /= length

            player.vel.x = wish.x * player.move_speed
            player.vel.z = wish.z * player.move_speed

            # ----- jump / gravity -----
            if rl.is_key_pressed(rl.KEY_SPACE) and player.on_ground:
                player.vel.y = player.jump_speed
                player.on_ground = False

            player.vel.y -= player.gravity * dt

            # ----- integrate -----
            player.pos.x += player.vel.x * dt
            player.pos.y += player.vel.y * dt
            player.pos.z += player.vel.z * dt

            # ground plane collision (y = 0)
            if player.pos.y <= ground_at(player.pos.x, player.pos.z):
                player.pos.y = ground_at(player.pos.x, player.pos.z)
                player.vel.y = 0
                player.on_ground = True

            # ----- camera follows player -----
            cam.position = rl.Vector3(
                player.pos.x,
                player.pos.y + player.eye_height,
                player.pos.z,
            )
            cam.target = rl.Vector3(
                cam.position.x + math.sin(player.yaw) * math.cos(player.pitch),
                cam.position.y + math.sin(player.pitch),
                cam.position.z - math.cos(player.yaw) * math.cos(player.pitch),
            )

            # ----- draw -----
            rl.begin_drawing()
            rl.clear_background(rl.SKYBLUE)

            rl.begin_mode_3d(cam)

            # ground + grid so you can actually see movement
            rl.draw_plane(rl.Vector3(0, 0, 0), rl.Vector2(80, 80), rl.Color(149, 6, 6,255))
            #rl.draw_grid(40, 1.0)

            # scattered cubes as landmarks
            for i in range(-4, 5):
                for j in range(-4, 5):
                    if i == 0 and j == 0:
                        continue
            for i in cubes:
                pos = rl.Vector3(i[0], i[1] , i[2])
                if pos.x%2 == 0:
                    if pos.z%2 == 0:
                        color = colors[0]
                    else:
                        color = colors[1]
                else:
                    if pos.z%2 == 0:
                        color = colors[2]
                    else:
                        color = colors[3]
                rl.draw_cube(pos, 1, 1, 1, color)
                rl.draw_cube_wires(pos, 1, 1, 1, rl.MAROON)

            rl.end_mode_3d()

            # HUD
            cx, cy = rl.get_screen_width() // 2, rl.get_screen_height() // 2
            rl.draw_line(cx - 6, cy, cx + 6, cy, rl.BLACK)
            rl.draw_line(cx, cy - 6, cx, cy + 6, rl.BLACK)
            if player.playing:
                rl.draw_text(f"FPS: {rl.get_fps()}", 10, 10, 20, rl.DARKGRAY)
                rl.draw_text(f"POS: {player.pos.x:.1f}, {player.pos.y:.1f}, {player.pos.z:.1f}",
                             10, 35, 20, rl.DARKGRAY)
                rl.draw_text("WASD move | SPACE jump | MOUSE look | ESC quit",
                             10, 60, 20, rl.DARKGRAY)
                rl.draw_text(f"time: {player.frame}", 10, 50, 20, rl.DARKGRAY)
                rl.draw_text(f"time: {5 - player.frame%5:.2f}", 500, 0, 50, rl.RED)
            else:
                if player.win:
                    rl.draw_text(f"YOU Win", 250, 50, 75, rl.RED)
                else:
                    rl.draw_text(f"YOU LOST!", 250, 50, 75, rl.RED)
                    rl.draw_text(f"returning in {5- player.frame + player.losttime:.2f}", 250, 250, 75, rl.RED)

            rl.end_drawing()


            if not(player.playing):
                #print(player.frame , player.losttime, player.wintime)
                if player.frame-5 > player.losttime and player.win == False:
                    game.playing=False
                    game.start = True
                    rl.enable_cursor()
                if player.frame-5 > player.wintime and player.win == True:
                    game.playing = False
                    game.start = True
                    rl.enable_cursor()

            if player.frame > 4:
                if player.pos.y < 1:
                    if player.playing:
                        player.losttime = player.frame
                    player.playing = False
                    #print('Game lost')
            if 5-player.frame%5 + 0.1 > 0 and 5-player.frame%5 -0.1 < 0 and player.frame-player.lastrm > 1:
                player.lastrm = player.frame
                rm = []
                for i in range(2*player.cubes):
                    if len(cubes) <= player.end:
                        if player.playing:
                            #print("win")
                            player.win = True
                            player.playing = False
                            player.wintime = player.frame
                    else:
                        print(len(cubes))
                        a = random.randint(1,len(cubes))
                        cubes.pop(a-1)
                

        # yield to asyncio — raylib's end_drawing() already does the
        # fps wait, so sleep(0) is enough; we're "using asyncio" without
        # overcomplicating anything.
        await asyncio.sleep(0)

    rl.close_window()
    rl.unload_music_stream(music)
    pygame.mixer.music.stop()
    pygame.mixer.quit()
    rl.unload_sound(intro)
    rl.close_audio_device()


if __name__ == "__main__":
    asyncio.run(main())
