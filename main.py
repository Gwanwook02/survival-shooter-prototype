import pygame
import random
import math
#-----밑에 코드는 AI가 아니다.-------------
# 초기화
pygame.init()

# 화면 크기 설정
WIDTH, HEIGHT = 1200, 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Survival")

# 색상 설정
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# FPS 설정
clock = pygame.time.Clock()
FPS = 60


# 캐릭터 클래스
class Player(pygame.sprite.Sprite):
    health = 10
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT // 2)
        self.speed = 5
        self.health = 3

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_s]:
            self.rect.y += self.speed

        # 화면 밖으로 나가지 않도록 제한
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT
    
#-----------------------------------------
# 적 클래스
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = self.generate_position(player)
        self.speed = random.randint(2, 4)
#-----밑에 함수는 AI가 짠 코드가 아니다.----
    def generate_position(self, player):
        # 무한 루프를 돌면서 플레이어와의 거리가 30픽셀 이상인 위치를 찾는다.
        while True:
            x = random.randint(-100, WIDTH + 100)
            y = random.randint(-100, HEIGHT + 100)

            # 플레이어와 적 사이의 거리 계산
            distance = math.sqrt((x - player.rect.x) ** 2 + (y - player.rect.y) ** 2)
            
            # 만약 거리가 30픽셀 이상이면 해당 위치에 적을 생성
            if distance >= 30:
                return x, y
#--------------------------------------------------
    def update(self):
        # 플레이어를 추적하는 로직
        player = player_group.sprites()[0]
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        distance = math.sqrt(dx**2 + dy**2)
        if distance != 0:
            dx /= distance
            dy /= distance
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed

# 총알 클래스
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, direction):
        super().__init__()
        self.image = pygame.Surface((10, 10))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.direction = direction
        self.speed = 7
    # 총알 발사 속도 밑 화면 밖으로 나가면 자동 삭제되는 함수
    def update(self):
        self.rect.x += self.direction[0] * self.speed
        self.rect.y += self.direction[1] * self.speed
        if self.rect.left < 0 or self.rect.right > WIDTH or self.rect.top < 0 or self.rect.bottom > HEIGHT:
            self.kill()

# 게임 루프
def game_loop():
    global player
    running = True
    score = 0
    health = 3
    

    # 그룹 설정
    all_sprites = pygame.sprite.Group()
    enemy_group = pygame.sprite.Group()
    bullet_group = pygame.sprite.Group()
    global player_group
    player_group = pygame.sprite.Group()

    # 플레이어 생성
    player = Player()
    all_sprites.add(player)
    player_group.add(player)

    # 적 생성 시간 틱 주기
    enemy_time = 600
    last_enemy_time = pygame.time.get_ticks()

    


    while running:
        
        clock.tick(FPS)
        screen.fill(BLACK)

        #현재 시간.
        now_time = pygame.time.get_ticks()

        # 이벤트 처리
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
#///////////////이부분은 AI를 사용하고 수정한 코드이다.//////////////////////
            if event.type == pygame.MOUSEBUTTONDOWN:
                
                # 마우스 클릭 시 총알 발사
                mouse_x, mouse_y = pygame.mouse.get_pos()
                dx = mouse_x - player.rect.centerx
                dy = mouse_y - player.rect.centery
                distance = math.sqrt(dx**2 + dy**2)
                if distance != 0:
                    dx /= distance
                    dy /= distance
                bullet = Bullet(player.rect.centerx, player.rect.centery, (dx, dy))
                all_sprites.add(bullet)
                bullet_group.add(bullet)

        #주어진 시간마다 적 생성하기
        if now_time - last_enemy_time > enemy_time:
            enemy = Enemy()
            all_sprites.add(enemy)
            enemy_group.add(enemy)
            last_enemy_time = now_time #마지막 생성시간 현재 시간으로 초기화

        # 적과 총알 충돌 처리
        for bullet in bullet_group:
            enemies_hit = pygame.sprite.spritecollide(bullet, enemy_group, True)
            for enemy in enemies_hit:
                bullet.kill()
                score += 1
    #----------- 이 코드는 AI가 아니다.-------------------------- 
        # 적과 플레이어 충돌 처리
        for enemy in enemy_group:
            player_hit = pygame.sprite.spritecollide(player, enemy_group, False)
            if player_hit:
                for enemy in player_hit:
                    health -= 1
                    enemy.kill()
               
                # 체력이 0을 달성하면 게임 오버 메시지 출력 후 프로그램 종료
                if health <= 0:
                    game_over_text = font.render("game over!", True, RED)
                    screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - game_over_text.get_height() // 2))
                    pygame.display.update()
                    pygame.time.delay(2000)
                    running = False
        # 점수 10을 달성하면 클리어 메시지 출력 후 프로그램 종료
        if score >= 10:
            game_clear_text = font.render("game clear!", True, RED)
            screen.blit(game_clear_text, (WIDTH // 2 - game_clear_text.get_width() // 2, HEIGHT // 2 - game_clear_text.get_height() // 2))
            pygame.display.update()
            pygame.time.delay(2000)  # 2초 후 게임 종료
            running = False
    #----------------------------------------------------------------                
        # 스프라이트 업데이트
        all_sprites.update()

        # 화면에 그리기
        all_sprites.draw(screen)
#///////////////////////////////////////////////////////////////////
        # 점수 표시
        font = pygame.font.SysFont("Arial", 24)
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        health_text = font.render(f"Health: {health}", True, WHITE)
        screen.blit(health_text, (WIDTH - 150, 10))

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    game_loop()
