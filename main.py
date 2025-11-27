import pygame, sys, random, time, cv2


pygame.init()


scr = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
W, H = scr.get_size();clk = pygame.time.Clock()
WHITE, RED, GREEN = (255,255,255), (255,0,0), (144,238,144)
font = pygame.font.SysFont("Arial", 36)


vid = cv2.VideoCapture("20673-311357896.mp4")
if not vid.isOpened(): print("Нет background.mp4"); sys.exit()

hit = pygame.mixer.Sound("ball-passing-sound.mp3")
win1 = pygame.mixer.Sound("win1.mp3"); win2 = pygame.mixer.Sound("win2.mp3")
pygame.mixer.music.load("best-background-music-no-copyright-244084.mp3")
vol, music_on = 0.2, True
pygame.mixer.music.set_volume(vol); pygame.mixer.music.play(-1)


pw, ph, bs, ps = 10, 100, 20, 6
p1x, p1y, p2x, p2y = 50, H//2-ph//2, W-60, H//2-ph//2
bx, by, bdx, bdy, delay, start = W//2, H//2, 0, 0, 2, time.time()
s1 = s2 = 0; paused = False

def reset(): 
    global bx, by, bdx, bdy, start
    bx, by, bdx, bdy, start = W//2, H//2, 0, 0, time.time()
def launch(): 
    global bdx, bdy; bdx, bdy = random.choice([-5,5]), random.choice([-3,3])

def menu():
    scr.fill((0,0,0))
    txt = [("Меню",60),(f"Музыка: {'Вкл' if music_on else 'Выкл'}",40),
           (f"Громкость: {int(vol*100)}%",40),("ESC - продолжить, Q - выход",30)]
    for i,(t,s) in enumerate(txt): scr.blit(pygame.font.SysFont("Arial",s).render(t,1,WHITE),(200,150+i*60))
    pygame.display.flip()

reset()
while True:
    ret, frame = vid.read()
    if not ret: vid.set(cv2.CAP_PROP_POS_FRAMES,0); ret, frame = vid.read()
    frame = cv2.cvtColor(cv2.resize(frame,(W,H)), cv2.COLOR_BGR2RGB)
    scr.blit(pygame.surfarray.make_surface(frame.swapaxes(0,1)), (0,0))

    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()
    k = pygame.key.get_pressed()
    if k[pygame.K_ESCAPE] and not paused: paused=True; time.sleep(0.2)
    while paused:
        menu()
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
        k = pygame.key.get_pressed()
        if k[pygame.K_ESCAPE]: paused=False; time.sleep(0.2)
        if k[pygame.K_q]: pygame.quit(); sys.exit()
        if k[pygame.K_m]:
            music_on=not music_on
            (pygame.mixer.music.play(-1) if music_on else pygame.mixer.music.stop()); time.sleep(0.2)
        if k[pygame.K_UP]: vol=min(vol+0.05,1); pygame.mixer.music.set_volume(vol); time.sleep(0.1)
        if k[pygame.K_DOWN]: vol=max(vol-0.05,0); pygame.mixer.music.set_volume(vol); time.sleep(0.1)

    
    if k[pygame.K_w] and p1y>0: p1y-=ps
    if k[pygame.K_s] and p1y<H-ph: p1y+=ps
    if k[pygame.K_UP] and p2y>0: p2y-=ps
    if k[pygame.K_DOWN] and p2y<H-ph: p2y+=ps
    if not bdx and time.time()-start>delay: launch()
    bx+=bdx; by+=bdy
    if by<=0 or by>=H-bs: bdy*=-1; hit.play()

    p1,p2,ball=pygame.Rect(p1x,p1y,pw,ph),pygame.Rect(p2x,p2y,pw,ph),pygame.Rect(bx,by,bs,bs)
    if ball.colliderect(p1): bdx=abs(bdx)*1.1; bdy*=1.1; bx=p1.right; hit.play()
    if ball.colliderect(p2): bdx=-abs(bdx)*1.1; bdy*=1.1; bx=p2.left-bs; hit.play()
    if bx<=0: s2+=1; (win2.play() if music_on else None); reset()
    if bx>=W-bs: s1+=1; (win1.play() if music_on else None); reset()

    
    pygame.draw.rect(scr, RED, p1); pygame.draw.rect(scr, RED, p2)
    pygame.draw.ellipse(scr, GREEN, ball); pygame.draw.aaline(scr, WHITE, (W//2,0),(W//2,H))
    scr.blit(font.render(f"{s1}:{s2}",1,WHITE),(W//2-20,20))

    pygame.display.flip(); clk.tick(60)
