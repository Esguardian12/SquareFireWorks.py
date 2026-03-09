import pygame,random,math, time
pygame.init()
W,H = 1000,700
s = pygame.display.set_mode((W,H))
clk = pygame.time.Clock()
t0 = time.time()
BLACK = (0,0,0)
PRIMARY = (0,255,0)
ACCENT = (255,255,255)
letters = list("GRAVITY")
objs = []
for i in range(180):
    objs.append([random.uniform(0,W),
                 random.uniform(0,H),
                 random.uniform(-50,50),
                 random.uniform(-50,50),
                 random.choice(letters),
                 random.random()])
fade = pygame.Surface((W,H))
fade.fill(BLACK)
fade.set_alpha(35)
while True:
    dt = clk.tick(60)/1000
    t = time.time()-t0
    if t > 15:
        pygame.quit()
        exit()
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()
    s.blit(fade,(0,0))
    phase = int(t//3.75)
    cx = W/2 + math.sin(t*0.5)*200
    cy = H/2 + math.cos(t*0.5)*150
    for o in objs:
        x,y,vx,vy,ch,seed = o
        if phase == 0:
            vy += 80*dt
        elif phase == 1:
            vy -= 120*dt
        elif phase == 2:
            dx = x-cx
            dy = y-cy
            dist = math.hypot(dx,dy)+0.001
            force = 200/dist
            vx += dx/dist*500*dt
            vy += dy/dist*500*dt
        x += vx * dt
        y += vy * dt
        o[0],o[1],o[2],o[3] = x,y,vx,vy
        size = 12 + abs(math.sin(t*5+seed))*10
        col = PRIMARY if random.random()>0.04 else ACCENT
        if random.random() < 0.2:
            surf = pygame.font.SysFont("Consolas", int(size), bold = True).render(ch,True,col)
            s.blit(surf,(x-size/2,y-size/2))
        else:
            pygame.draw.rect(s,col,(x,y,size*0.5,size*0.5))
        pygame.display.flip()