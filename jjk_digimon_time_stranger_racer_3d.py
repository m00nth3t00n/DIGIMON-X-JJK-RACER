import pygame
import math
import random
import sys

pygame.init()

WIDTH, HEIGHT = 1100, 720
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("JJK x Digimon Story: Time Stranger — 3D Stunt Racer")
clock = pygame.time.Clock()

# Colors
BLACK = (10, 12, 20)
WHITE = (245, 248, 255)
GRAY = (50, 55, 70)
DARK_GRAY = (24, 28, 38)
GOLD = (255, 210, 60)
CYAN = (0, 235, 255)
PURPLE = (165, 65, 255)
RED = (255, 60, 85)
GREEN = (50, 235, 130)
ORANGE = (255, 145, 45)
PINK = (255, 110, 180)
SKIN = (242, 200, 170)

font_title = pygame.font.SysFont("arial", 34, bold=True)
font_sub = pygame.font.SysFont("arial", 20, bold=True)
font_ui = pygame.font.SysFont("arial", 17, bold=True)
font_sm = pygame.font.SysFont("arial", 14)

# Full Roster with 3D Character Appearance Attributes
ROSTER = [
    # Jujutsu Kaisen
    {"name": "Satoru Gojo", "series": "JJK", "vehicle": "Limitless Hypercar", "type": "Car",
     "color": CYAN, "accent": WHITE, "hair": WHITE, "outfit": (22, 24, 34), "headgear": "blindfold",
     "speed": 9.8, "handling": 9.2, "trick_bonus": 1.35, "special": "Hollow Purple Boost"},
    {"name": "Yuji Itadori", "series": "JJK", "vehicle": "Black Flash Street GT", "type": "Car",
     "color": RED, "accent": ORANGE, "hair": PINK, "outfit": (25, 28, 42), "headgear": "hood_red",
     "speed": 9.3, "handling": 9.0, "trick_bonus": 1.30, "special": "Divergent Fist Surge"},
    {"name": "Megumi Fushiguro", "series": "JJK", "vehicle": "Ten Shadows Superbike", "type": "Motorcycle",
     "color": (55, 95, 195), "accent": CYAN, "hair": (22, 25, 35), "outfit": (25, 30, 48), "headgear": "spiky",
     "speed": 9.1, "handling": 9.6, "trick_bonus": 1.40, "special": "Nue Aero Glide"},
    {"name": "Nobara Kugisaki", "series": "JJK", "vehicle": "Straw Doll Chopper", "type": "Motorcycle",
     "color": ORANGE, "accent": GOLD, "hair": (185, 105, 55), "outfit": (28, 32, 48), "headgear": "bob",
     "speed": 8.9, "handling": 9.4, "trick_bonus": 1.35, "special": "Hairpin Nitro Burst"},
    {"name": "Ryomen Sukuna", "series": "JJK", "vehicle": "Malevolent Shrine V12", "type": "Car",
     "color": (195, 25, 55), "accent": BLACK, "hair": PINK, "outfit": (235, 230, 220), "headgear": "sukuna",
     "speed": 10.0, "handling": 8.8, "trick_bonus": 1.45, "special": "Cleave Shockwave"},
    {"name": "Kento Nanami", "series": "JJK", "vehicle": "7:3 Ratio Executive Coupe", "type": "Car",
     "color": GOLD, "accent": (75, 115, 165), "hair": GOLD, "outfit": (185, 165, 130), "headgear": "goggles",
     "speed": 9.0, "handling": 9.5, "trick_bonus": 1.25, "special": "Overtime Overdrive"},
    {"name": "Maki Zenin", "series": "JJK", "vehicle": "Heavenly Restriction Moto", "type": "Motorcycle",
     "color": GREEN, "accent": WHITE, "hair": (35, 85, 55), "outfit": (28, 32, 45), "headgear": "ponytail",
     "speed": 9.6, "handling": 9.8, "trick_bonus": 1.50, "special": "Playful Cloud Spin"},
    {"name": "Yuta Okkotsu", "series": "JJK", "vehicle": "Rika Phantom Roadster", "type": "Car",
     "color": WHITE, "accent": PURPLE, "hair": (25, 25, 32), "outfit": WHITE, "headgear": "none",
     "speed": 9.7, "handling": 9.1, "trick_bonus": 1.35, "special": "Pure Love Beam Dash"},
    {"name": "Toji Fushiguro", "series": "JJK", "vehicle": "Inverted Spear Cafe Racer", "type": "Motorcycle",
     "color": (85, 85, 105), "accent": RED, "hair": (20, 20, 25), "outfit": (35, 35, 42), "headgear": "none",
     "speed": 9.9, "handling": 9.7, "trick_bonus": 1.48, "special": "Zero Cursed Energy Warp"},
    {"name": "Suguru Geto", "series": "JJK", "vehicle": "Cursed Spirit Cruiser", "type": "Motorcycle",
     "color": PURPLE, "accent": GOLD, "hair": (20, 20, 28), "outfit": (45, 35, 75), "headgear": "bun",
     "speed": 9.2, "handling": 9.3, "trick_bonus": 1.32, "special": "Uzumaki Vortex"},

    # Digimon Story: Time Stranger
    {"name": "Dan Yuki & Patamon", "series": "Time Stranger", "vehicle": "ADAMAS Chrono Rally", "type": "Car",
     "color": ORANGE, "accent": WHITE, "hair": (70, 50, 35), "outfit": (230, 115, 35), "headgear": "visor",
     "speed": 9.1, "handling": 9.4, "trick_bonus": 1.32, "special": "Air Shot Sky Flip"},
    {"name": "Kanan Yuki & Gomamon", "series": "Time Stranger", "vehicle": "ADAMAS Wave Interceptor", "type": "Car",
     "color": CYAN, "accent": PURPLE, "hair": (65, 55, 85), "outfit": (45, 165, 215), "headgear": "visor",
     "speed": 9.0, "handling": 9.5, "trick_bonus": 1.30, "special": "Marching Fishes Drift"},
    {"name": "Inori Misono & Aegiomon", "series": "Time Stranger", "vehicle": "Olympos Thunder Bike", "type": "Motorcycle",
     "color": GOLD, "accent": RED, "hair": (135, 75, 55), "outfit": (240, 235, 245), "headgear": "horns",
     "speed": 9.5, "handling": 9.6, "trick_bonus": 1.45, "special": "Lightning Bolt Wheelie"},
    {"name": "DemiDevimon (Agent)", "series": "Time Stranger", "vehicle": "Shinjuku Shadow Trike", "type": "Motorcycle",
     "color": PURPLE, "accent": RED, "hair": (45, 35, 85), "outfit": (45, 35, 85), "headgear": "wings",
     "speed": 9.2, "handling": 9.3, "trick_bonus": 1.38, "special": "Demi Dart Boost"},
    {"name": "Kyoko Kuremi", "series": "Time Stranger", "vehicle": "Cyber Sleuth Alphamon GT", "type": "Car",
     "color": (40, 40, 50), "accent": GOLD, "hair": GOLD, "outfit": (185, 145, 85), "headgear": "none",
     "speed": 9.6, "handling": 9.2, "trick_bonus": 1.35, "special": "Ouryuken Hyper Surge"},
    {"name": "Mirei Mikagura", "series": "Time Stranger", "vehicle": "In-Between Twin Moto", "type": "Motorcycle",
     "color": PINK, "accent": CYAN, "hair": (220, 210, 235), "outfit": (85, 45, 115), "headgear": "none",
     "speed": 9.4, "handling": 9.7, "trick_bonus": 1.42, "special": "Angewomon/LadyDevimon Spin"},
    {"name": "Minervamon", "series": "Time Stranger", "vehicle": "Olympos XII Serpent Buggy", "type": "Car",
     "color": GREEN, "accent": GOLD, "hair": GOLD, "outfit": (55, 165, 95), "headgear": "horns",
     "speed": 9.7, "handling": 9.0, "trick_bonus": 1.40, "special": "Strike Roll Tornado"},
    {"name": "Coronamon & Lunamon", "series": "Time Stranger", "vehicle": "Eclipse Dual Superbike", "type": "Motorcycle",
     "color": (255, 100, 60), "accent": (110, 150, 255), "hair": ORANGE, "outfit": (110, 145, 255), "headgear": "horns",
     "speed": 9.5, "handling": 9.5, "trick_bonus": 1.44, "special": "Corona-Lunar Eclipse Flip"},
    {"name": "Jupitermon", "series": "Time Stranger", "vehicle": "Wrathful Thunder Chariot", "type": "Car",
     "color": GOLD, "accent": CYAN, "hair": WHITE, "outfit": GOLD, "headgear": "horns",
     "speed": 10.0, "handling": 9.1, "trick_bonus": 1.46, "special": "Mabolt Overdrive"},
    {"name": "Omnimon Alter-S", "series": "Time Stranger", "vehicle": "Grey-Garuru Fusion Bike", "type": "Motorcycle",
     "color": WHITE, "accent": ORANGE, "hair": WHITE, "outfit": WHITE, "headgear": "horns",
     "speed": 9.9, "handling": 9.6, "trick_bonus": 1.50, "special": "Transcendent Sword Nitro"},
]

TRACKS = [
    {"name": "Shibuya Incident 3D Highway", "road": (38, 40, 52), "stripe": PURPLE, "sky": (16, 10, 28), "grid": (85, 35, 140)},
    {"name": "Shinjuku Time Rift 3D", "road": (30, 44, 58), "stripe": CYAN, "sky": (8, 22, 36), "grid": (20, 130, 160)},
    {"name": "Olympos XII Sky Circuit 3D", "road": (52, 46, 62), "stripe": GOLD, "sky": (28, 20, 44), "grid": (160, 130, 40)},
]

TRICKS = [
    ("360 CURSED BARREL ROLL", 300),
    ("DIGITAL BACKFLIP", 400),
    ("BLACK FLASH WHEELIE", 350),
    ("TIME STRANGER CORKSCREW", 550),
    ("DOMAIN EXPANSION AERIAL", 700),
]

CAMERA_MODES = [
    "THIRD-PERSON (Chase Cam)",
    "FIRST-PERSON (Cockpit / Visor POV)",
    "SECOND-PERSON (Front Reverse Cam)",
]


# --- 3D MATH & RENDERING ENGINE ---
def rotate_point(pt, pitch, yaw, roll):
    x, y, z = pt
    if roll != 0:
        cr, sr = math.cos(roll), math.sin(roll)
        x, y = x * cr - y * sr, x * sr + y * cr
    if pitch != 0:
        cp, sp = math.cos(pitch), math.sin(pitch)
        y, z = y * cp - z * sp, y * sp + z * cp
    if yaw != 0:
        cy, sy = math.cos(yaw), math.sin(yaw)
        x, z = x * cy + z * sy, -x * sy + z * cy
    return (x, y, z)


def project_3d(pt, cam_pos, cam_yaw=0.0, cam_pitch=0.0, fov=540.0):
    dx = pt[0] - cam_pos[0]
    dy = pt[1] - cam_pos[1]
    dz = pt[2] - cam_pos[2]

    if cam_yaw != 0:
        cy, sy = math.cos(-cam_yaw), math.sin(-cam_yaw)
        dx, dz = dx * cy + dz * sy, -dx * sy + dz * cy
    if cam_pitch != 0:
        cp, sp = math.cos(-cam_pitch), math.sin(-cam_pitch)
        dy, dz = dy * cp - dz * sp, dy * sp + dz * cp

    if dz <= 0.35:
        return None
    scale = fov / dz
    sx = WIDTH * 0.5 + dx * scale
    sy = HEIGHT * 0.52 - dy * scale
    return (sx, sy, dz)


def shade_color(color, factor):
    return (
        max(0, min(255, int(color[0] * factor))),
        max(0, min(255, int(color[1] * factor))),
        max(0, min(255, int(color[2] * factor))),
    )


def build_box_faces(cx, cy, cz, w, h, d, color):
    hw, hh, hd = w * 0.5, h * 0.5, d * 0.5
    v = [
        (cx - hw, cy - hh, cz - hd),
        (cx + hw, cy - hh, cz - hd),
        (cx + hw, cy + hh, cz - hd),
        (cx - hw, cy + hh, cz - hd),
        (cx - hw, cy - hh, cz + hd),
        (cx + hw, cy - hh, cz + hd),
        (cx + hw, cy + hh, cz + hd),
        (cx - hw, cy + hh, cz + hd),
    ]
    return [
        ([v[0], v[1], v[2], v[3]], shade_color(color, 0.85)),
        ([v[5], v[4], v[7], v[6]], shade_color(color, 0.95)),
        ([v[3], v[2], v[6], v[7]], shade_color(color, 1.12)),
        ([v[4], v[5], v[1], v[0]], shade_color(color, 0.55)),
        ([v[4], v[0], v[3], v[7]], shade_color(color, 0.75)),
        ([v[1], v[5], v[6], v[2]], shade_color(color, 0.78)),
    ]


def build_racer_mesh(racer):
    faces = []
    c1 = racer["color"]
    c2 = racer["accent"]
    is_car = racer["type"] == "Car"

    if is_car:
        faces += build_box_faces(0.0, 0.42, 0.0, 1.95, 0.48, 3.6, c1)
        faces += build_box_faces(0.0, 0.55, 1.35, 1.65, 0.32, 1.1, c2)
        faces += build_box_faces(0.0, 0.98, -1.55, 1.95, 0.12, 0.42, c2)
        faces += build_box_faces(-0.7, 0.75, -1.55, 0.12, 0.38, 0.25, BLACK)
        faces += build_box_faces(0.7, 0.75, -1.55, 0.12, 0.38, 0.25, BLACK)
        faces += build_box_faces(0.0, 0.85, 0.65, 1.55, 0.32, 0.12, (120, 220, 255))
        for wx in (-1.02, 1.02):
            for wz in (-1.15, 1.15):
                faces += build_box_faces(wx, 0.34, wz, 0.34, 0.68, 0.68, (22, 24, 30))
        driver_y = 0.72
        driver_z = -0.15
    else:
        faces += build_box_faces(0.0, 0.58, 0.0, 0.56, 0.54, 2.35, c1)
        faces += build_box_faces(0.0, 0.88, 0.68, 0.52, 0.42, 0.72, c2)
        faces += build_box_faces(0.0, 1.02, 0.45, 0.95, 0.10, 0.14, BLACK)
        faces += build_box_faces(0.0, 0.38, 1.12, 0.28, 0.76, 0.76, (22, 24, 30))
        faces += build_box_faces(0.0, 0.38, -1.12, 0.34, 0.76, 0.76, (22, 24, 30))
        driver_y = 0.85
        driver_z = -0.10

    # 3D Character Body & Head
    faces += build_box_faces(0.0, driver_y + 0.36, driver_z, 0.68, 0.68, 0.38, racer["outfit"])
    faces += build_box_faces(-0.42, driver_y + 0.42, driver_z + 0.28, 0.20, 0.22, 0.55, racer["outfit"])
    faces += build_box_faces(0.42, driver_y + 0.42, driver_z + 0.28, 0.20, 0.22, 0.55, racer["outfit"])
    faces += build_box_faces(-0.42, driver_y + 0.42, driver_z + 0.58, 0.18, 0.18, 0.18, SKIN)
    faces += build_box_faces(0.42, driver_y + 0.42, driver_z + 0.58, 0.18, 0.18, 0.18, SKIN)

    hy = driver_y + 0.94
    faces += build_box_faces(0.0, hy, driver_z + 0.04, 0.50, 0.50, 0.48, SKIN)
    faces += build_box_faces(0.0, hy + 0.24, driver_z, 0.56, 0.24, 0.56, racer["hair"])
    faces += build_box_faces(0.0, hy + 0.06, driver_z - 0.22, 0.54, 0.44, 0.16, racer["hair"])

    hg = racer["headgear"]
    if hg == "blindfold":
        faces += build_box_faces(0.0, hy + 0.04, driver_z + 0.25, 0.54, 0.18, 0.08, BLACK)
        faces += build_box_faces(0.0, hy + 0.38, driver_z, 0.52, 0.22, 0.50, WHITE)
    elif hg == "hood_red":
        faces += build_box_faces(0.0, driver_y + 0.68, driver_z - 0.12, 0.74, 0.24, 0.48, RED)
    elif hg == "sukuna":
        faces += build_box_faces(-0.18, hy + 0.02, driver_z + 0.25, 0.12, 0.14, 0.06, BLACK)
        faces += build_box_faces(0.18, hy + 0.02, driver_z + 0.25, 0.12, 0.14, 0.06, BLACK)
    elif hg == "goggles":
        faces += build_box_faces(0.0, hy + 0.04, driver_z + 0.25, 0.48, 0.14, 0.07, GREEN)
    elif hg == "visor":
        faces += build_box_faces(0.0, hy + 0.05, driver_z + 0.26, 0.52, 0.16, 0.08, CYAN)
    elif hg == "horns":
        faces += build_box_faces(-0.26, hy + 0.38, driver_z + 0.06, 0.12, 0.34, 0.14, GOLD)
        faces += build_box_faces(0.26, hy + 0.38, driver_z + 0.06, 0.12, 0.34, 0.14, GOLD)
    elif hg == "wings":
        faces += build_box_faces(-0.38, hy + 0.22, driver_z, 0.28, 0.22, 0.10, PURPLE)
        faces += build_box_faces(0.38, hy + 0.22, driver_z, 0.28, 0.22, 0.10, PURPLE)
    elif hg in ("ponytail", "bun"):
        faces += build_box_faces(0.0, hy + 0.26, driver_z - 0.32, 0.24, 0.26, 0.24, racer["hair"])

    return faces


def render_mesh(surf, mesh_faces, world_pos, rot_angles, cam_pos, cam_yaw, cam_pitch):
    pitch, yaw, roll = rot_angles
    wx, wy, wz = world_pos
    render_list = []

    for poly, col in mesh_faces:
        proj_pts = []
        avg_z = 0.0
        valid = True
        for local_pt in poly:
            rp = rotate_point(local_pt, pitch, yaw, roll)
            wp = (rp[0] + wx, rp[1] + wy, rp[2] + wz)
            pr = project_3d(wp, cam_pos, cam_yaw, cam_pitch)
            if pr is None:
                valid = False
                break
            proj_pts.append((pr[0], pr[1]))
            avg_z += pr[2]
        if valid and len(proj_pts) >= 3:
            x1, y1 = proj_pts[0]
            x2, y2 = proj_pts[1]
            x3, y3 = proj_pts[2]
            cross = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
            if cross < 0:
                render_list.append((avg_z / len(proj_pts), proj_pts, col))

    render_list.sort(key=lambda item: item[0], reverse=True)
    for _, pts, col in render_list:
        pygame.draw.polygon(surf, col, pts)
        pygame.draw.polygon(surf, shade_color(col, 0.55), pts, 1)


def select_screen():
    selected_idx = 0
    track_idx = 0
    filter_mode = "ALL"

    while True:
        filtered = [r for r in ROSTER if filter_mode == "ALL" or r["series"] == filter_mode]
        if selected_idx >= len(filtered):
            selected_idx = 0
        current = filtered[selected_idx]
        preview_mesh = build_racer_mesh(current)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RIGHT, pygame.K_d):
                    selected_idx = (selected_idx + 1) % len(filtered)
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    selected_idx = (selected_idx - 1) % len(filtered)
                elif event.key == pygame.K_TAB:
                    modes = ["ALL", "JJK", "Time Stranger"]
                    filter_mode = modes[(modes.index(filter_mode) + 1) % len(modes)]
                    selected_idx = 0
                elif event.key == pygame.K_t:
                    track_idx = (track_idx + 1) % len(TRACKS)
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return current, TRACKS[track_idx]

        screen.fill(BLACK)
        title = font_title.render("JJK x DIGIMON STORY: TIME STRANGER — 3D RACER", True, GOLD)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 22))

        sub = font_sm.render(
            f"[LEFT/RIGHT] Racer ({selected_idx + 1}/{len(filtered)})   [TAB] Filter: {filter_mode}   [T] Track   [ENTER] Start 3D Race!",
            True, CYAN
        )
        screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 68))

        card = pygame.Rect(80, 105, 940, 420)
        pygame.draw.rect(screen, DARK_GRAY, card, border_radius=16)
        pygame.draw.rect(screen, current["color"], card, 3, border_radius=16)

        badge_col = PURPLE if current["series"] == "JJK" else CYAN
        screen.blit(font_ui.render(f"SERIES: {current['series'].upper()}  |  VEHICLE: {current['type'].upper()}", True, badge_col), (115, 130))
        screen.blit(font_title.render(current["name"], True, WHITE), (115, 165))
        screen.blit(font_sub.render(f"Machine: {current['vehicle']}", True, GOLD), (115, 215))
        screen.blit(font_ui.render(f"Signature Boost: {current['special']}", True, GREEN), (115, 250))

        stats = [
            ("Top Speed", current["speed"] / 10.0, RED),
            ("Handling", current["handling"] / 10.0, CYAN),
            ("Trick Multiplier", (current["trick_bonus"] - 1.0) * 2.0, GOLD),
        ]
        for i, (label, val, col) in enumerate(stats):
            sy = 305 + i * 48
            screen.blit(font_ui.render(label, True, WHITE), (115, sy))
            pygame.draw.rect(screen, BLACK, (280, sy + 2, 240, 18), border_radius=6)
            pygame.draw.rect(screen, col, (280, sy + 2, int(240 * min(1.0, val)), 18), border_radius=6)

        pygame.draw.ellipse(screen, (16, 20, 30), (630, 390, 310, 75))
        turntable_yaw = pygame.time.get_ticks() * 0.0018
        render_mesh(
            screen, preview_mesh,
            world_pos=(2.35, -0.35, 6.2),
            rot_angles=(0.18, turntable_yaw, 0.0),
            cam_pos=(0.0, 1.3, 0.0),
            cam_yaw=0.0, cam_pitch=0.0
        )

        trk = TRACKS[track_idx]
        t_box = pygame.Rect(80, 545, 940, 130)
        pygame.draw.rect(screen, trk["sky"], t_box, border_radius=14)
        pygame.draw.rect(screen, trk["stripe"], t_box, 2, border_radius=14)
        screen.blit(font_sub.render(f"Selected 3D Circuit: {trk['name']}", True, WHITE), (115, 565))
        screen.blit(font_sm.render(
            "DURING RACE: Press [C] to switch 1st-Person, 2nd-Person (Front Reverse), & 3rd-Person Cameras!",
            True, GOLD
        ), (115, 602))
        screen.blit(font_sm.render(
            "Controls: A/D or Arrows = Steer | W/Up = Accelerate | SPACE = Jump | Q / E / F = 3D Tricks & Wheelies | SHIFT = Special Boost",
            True, (205, 215, 235)
        ), (115, 632))

        pygame.display.flip()
        clock.tick(FPS)


def race_game(racer, track):
    player_mesh = build_racer_mesh(racer)
    cam_mode = 0

    road_half_w = 6.5
    lanes = [-4.5, -1.5, 1.5, 4.5]

    px = 0.0
    py = 0.0
    pz = 0.0
    vx = 0.0
    vy = 0.0
    speed = 0.45
    base_max = 0.65 + racer["speed"] * 0.032

    boost_meter = 65.0
    boost_active = 0

    trick_pitch = 0.0
    trick_roll = 0.0
    in_trick = False
    wheelie_timer = 0
    combo_count = 0

    banner_text = ""
    banner_timer = 0
    score = 0
    health = 100
    target_z = 950.0

    world_objects = []
    next_spawn_z = 45.0

    while True:
        clock.tick(FPS)
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                if event.key == pygame.K_c:
                    cam_mode = (cam_mode + 1) % 3
                    banner_text = f"CAMERA: {CAMERA_MODES[cam_mode]}"
                    banner_timer = 65
                if event.key == pygame.K_SPACE and py == 0.0:
                    vy = 0.36
                if event.key in (pygame.K_q, pygame.K_e, pygame.K_f):
                    if py > 0.35 and not in_trick:
                        in_trick = True
                        trick_name, pts = random.choice(TRICKS)
                        combo_count += 1
                        earned = int(pts * racer["trick_bonus"] * combo_count)
                        score += earned
                        boost_meter = min(100.0, boost_meter + 22.0)
                        banner_text = f"{trick_name} x{combo_count}! +{earned}"
                        banner_timer = 75
                    elif py == 0.0 and wheelie_timer <= 0:
                        wheelie_timer = 35
                        pts = int(140 * racer["trick_bonus"])
                        score += pts
                        boost_meter = min(100.0, boost_meter + 10.0)
                        banner_text = f"{'3D WHEELIE' if racer['type']=='Motorcycle' else 'POWER DRIFT'}! +{pts}"
                        banner_timer = 50
                if event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT) and boost_meter >= 30 and boost_active <= 0:
                    boost_active = 90
                    boost_meter -= 30
                    banner_text = f"SPECIAL: {racer['special'].upper()}!"
                    banner_timer = 70

        steer_acc = 0.032 + racer["handling"] * 0.0022
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            vx -= steer_acc
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            vx += steer_acc
        vx *= 0.84
        px = max(-road_half_w + 1.0, min(road_half_w - 1.0, px + vx))

        target_spd = base_max + (0.36 if boost_active > 0 else (0.14 if (keys[pygame.K_UP] or keys[pygame.K_w]) else 0.0))
        speed += (target_spd - speed) * 0.06
        if boost_active > 0:
            boost_active -= 1

        if wheelie_timer > 0:
            wheelie_timer -= 1

        if py > 0.0 or vy > 0.0:
            py += vy
            vy -= 0.018
            if in_trick:
                trick_pitch += 0.24
                trick_roll += 0.18
            if py <= 0.0:
                py = 0.0
                vy = 0.0
                in_trick = False
                trick_pitch = 0.0
                trick_roll = 0.0
                combo_count = 0

        pz += speed

        while next_spawn_z < pz + 135.0:
            lx = random.choice(lanes)
            r = random.random()
            if r < 0.28:
                world_objects.append([lx, next_spawn_z, "ramp", GOLD, None])
            elif r < 0.54:
                world_objects.append([lx, next_spawn_z, "orb", CYAN, None])
            elif r < 0.80:
                rival_data = random.choice(ROSTER)
                world_objects.append([lx, next_spawn_z, "rival", rival_data["color"], build_racer_mesh(rival_data)])
            else:
                world_objects.append([lx, next_spawn_z, "hazard", PURPLE, None])
            next_spawn_z += random.uniform(18.0, 28.0)

        for obj in world_objects[:]:
            ox, oz, kind, col, omesh = obj
            if kind == "rival":
                obj[1] += speed * 0.35
                oz = obj[1]

            if oz < pz - 18.0:
                world_objects.remove(obj)
                continue

            if abs(ox - px) < 1.45 and abs(oz - pz) < 2.2:
                if kind == "ramp" and py < 0.6:
                    vy = 0.52
                    py = 0.05
                    banner_text = "MEGA 3D RAMP LAUNCH! PRESS Q / E / F!"
                    banner_timer = 65
                elif kind == "orb":
                    boost_meter = min(100.0, boost_meter + 25.0)
                    score += 200
                    world_objects.remove(obj)
                elif kind in ("hazard", "rival") and py < 0.85 and boost_active <= 0:
                    health -= 16
                    speed *= 0.65
                    world_objects.remove(obj)
                    banner_text = "CURSED COLLISION!"
                    banner_timer = 45
                elif kind in ("hazard", "rival") and boost_active > 0:
                    score += 300
                    world_objects.remove(obj)
                    banner_text = "SMASHED RIVAL! +300"
                    banner_timer = 45

        if cam_mode == 0:
            cam_pos = (px * 0.85, 3.1 + py * 0.6, pz - 6.8)
            cam_yaw = 0.0
            cam_pitch = -0.14
        elif cam_mode == 1:
            cam_pos = (px, 1.58 + py, pz + 0.55)
            cam_yaw = -vx * 0.35
            cam_pitch = -0.05 + (0.18 if wheelie_timer > 0 else 0.0)
        else:
            cam_pos = (px * 0.9, 2.55 + py * 0.5, pz + 6.4)
            cam_yaw = math.pi
            cam_pitch = -0.12

        screen.fill(track["sky"])
        horizon_y = int(HEIGHT * 0.52)
        pygame.draw.rect(screen, shade_color(track["sky"], 0.65), (0, horizon_y, WIDTH, HEIGHT - horizon_y))

        z_start = int(pz) - 16
        z_end = int(pz) + 125
        for zi in range(z_start, z_end, 4):
            z1, z2 = float(zi), float(zi + 4)
            p_fl = project_3d((-road_half_w, 0.0, z1), cam_pos, cam_yaw, cam_pitch)
            p_fr = project_3d((road_half_w, 0.0, z1), cam_pos, cam_yaw, cam_pitch)
            p_bl = project_3d((-road_half_w, 0.0, z2), cam_pos, cam_yaw, cam_pitch)
            p_br = project_3d((road_half_w, 0.0, z2), cam_pos, cam_yaw, cam_pitch)

            if p_fl and p_fr and p_bl and p_br:
                alt = 1.0 if (zi // 4) % 2 == 0 else 0.88
                rcol = shade_color(track["road"], alt)
                pygame.draw.polygon(screen, rcol, [(p_fl[0], p_fl[1]), (p_fr[0], p_fr[1]), (p_br[0], p_br[1]), (p_bl[0], p_bl[1])])
                pygame.draw.line(screen, track["stripe"], (p_fl[0], p_fl[1]), (p_bl[0], p_bl[1]), 3)
                pygame.draw.line(screen, track["stripe"], (p_fr[0], p_fr[1]), (p_br[0], p_br[1]), 3)

                if (zi // 4) % 2 == 0:
                    c1 = project_3d((0.0, 0.02, z1), cam_pos, cam_yaw, cam_pitch)
                    c2 = project_3d((0.0, 0.02, z2), cam_pos, cam_yaw, cam_pitch)
                    if c1 and c2:
                        pygame.draw.line(screen, WHITE, (c1[0], c1[1]), (c2[0], c2[1]), 2)

        visible_objs = sorted(world_objects, key=lambda o: abs(o[1] - cam_pos[2]), reverse=True)
        for ox, oz, kind, col, omesh in visible_objs:
            if kind == "rival" and omesh:
                render_mesh(screen, omesh, (ox, 0.0, oz), (0.0, 0.0, 0.0), cam_pos, cam_yaw, cam_pitch)
            elif kind == "ramp":
                ramp_faces = [
                    ([(-1.1, 0.0, -1.5), (1.1, 0.0, -1.5), (1.1, 0.95, 1.5), (-1.1, 0.95, 1.5)], GOLD),
                    ([(-1.1, 0.0, 1.5), (1.1, 0.0, 1.5), (1.1, 0.95, 1.5), (-1.1, 0.95, 1.5)], ORANGE),
                ]
                render_mesh(screen, ramp_faces, (ox, 0.0, oz), (0.0, 0.0, 0.0), cam_pos, cam_yaw, cam_pitch)
            elif kind == "orb":
                orb_faces = build_box_faces(0.0, 0.75, 0.0, 0.85, 0.85, 0.85, CYAN)
                render_mesh(screen, orb_faces, (ox, 0.0, oz), (0.4, pygame.time.get_ticks() * 0.004, 0.4), cam_pos, cam_yaw, cam_pitch)
            elif kind == "hazard":
                haz_faces = build_box_faces(0.0, 0.65, 0.0, 1.2, 1.2, 1.2, PURPLE)
                render_mesh(screen, haz_faces, (ox, 0.0, oz), (0.0, pygame.time.get_ticks() * 0.002, 0.0), cam_pos, cam_yaw, cam_pitch)

        wheelie_pitch = 0.36 if wheelie_timer > 0 else 0.0
        player_rot = (
            trick_pitch + wheelie_pitch,
            -vx * 0.45,
            trick_roll - vx * 0.55
        )
        if cam_mode in (0, 2):
            render_mesh(screen, player_mesh, (px, py, pz), player_rot, cam_pos, cam_yaw, cam_pitch)
        else:
            if racer["type"] == "Car":
                pygame.draw.rect(screen, racer["color"], (0, HEIGHT - 95, WIDTH, 95))
                pygame.draw.rect(screen, BLACK, (WIDTH // 2 - 140, HEIGHT - 115, 280, 45), border_radius=12)
                pygame.draw.line(screen, racer["accent"], (0, 0), (140, HEIGHT - 95), 8)
                pygame.draw.line(screen, racer["accent"], (WIDTH, 0), (WIDTH - 140, HEIGHT - 95), 8)
            else:
                pygame.draw.line(screen, BLACK, (WIDTH // 2 - 260, HEIGHT - 65), (WIDTH // 2 + 260, HEIGHT - 65), 14)
                pygame.draw.circle(screen, racer["color"], (WIDTH // 2, HEIGHT - 55), 55)

        pygame.draw.rect(screen, DARK_GRAY, (16, 16, 250, 185), border_radius=12)
        screen.blit(font_ui.render(racer["name"], True, GOLD), (28, 24))
        screen.blit(font_sm.render(f"Score: {score}", True, WHITE), (28, 52))
        screen.blit(font_sm.render(f"Speed: {int(speed * 290)} km/h", True, CYAN), (28, 76))
        screen.blit(font_sm.render(f"Integrity: {max(0, health)}%", True, GREEN if health > 40 else RED), (28, 100))
        screen.blit(font_sm.render(f"[C] {CAMERA_MODES[cam_mode]}", True, GOLD), (28, 126))

        pygame.draw.rect(screen, BLACK, (28, 156, 220, 16), border_radius=5)
        pygame.draw.rect(screen, PURPLE if boost_meter < 30 else CYAN, (28, 156, int(220 * (boost_meter / 100.0)), 16), border_radius=5)

        prog = min(1.0, pz / target_z)
        pygame.draw.rect(screen, DARK_GRAY, (WIDTH - 226, 16, 210, 72), border_radius=12)
        screen.blit(font_sm.render("3D Circuit Progress", True, WHITE), (WIDTH - 212, 24))
        pygame.draw.rect(screen, BLACK, (WIDTH - 212, 50, 180, 18), border_radius=5)
        pygame.draw.rect(screen, GOLD, (WIDTH - 212, 50, int(180 * prog), 18), border_radius=5)

        if banner_timer > 0:
            banner_timer -= 1
            b_surf = font_sub.render(banner_text, True, GOLD)
            screen.blit(b_surf, (WIDTH // 2 - b_surf.get_width() // 2, 105))

        pygame.display.flip()

        if health <= 0 or pz >= target_z:
            end_screen(health > 0, score, racer)
            return


def end_screen(won, score, racer):
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                    return

        screen.fill(BLACK)
        t1 = font_title.render("3D FINISH LINE CROSSED!" if won else "VEHICLE WRECKED!", True, GREEN if won else RED)
        t2 = font_sub.render(f"Racer: {racer['name']} ({racer['vehicle']})", True, WHITE)
        t3 = font_title.render(f"Final Stunt Score: {score}", True, GOLD)
        t4 = font_sm.render("Press ENTER or SPACE to return to Character Select", True, CYAN)

        screen.blit(t1, (WIDTH // 2 - t1.get_width() // 2, 190))
        screen.blit(t2, (WIDTH // 2 - t2.get_width() // 2, 265))
        screen.blit(t3, (WIDTH // 2 - t3.get_width() // 2, 325))
        screen.blit(t4, (WIDTH // 2 - t4.get_width() // 2, 420))
        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    while True:
        chosen_racer, chosen_track = select_screen()
        race_game(chosen_racer, chosen_track)
