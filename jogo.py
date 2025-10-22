import pgzrun
from math import sin
from random import randint, choice
from pygame import Rect

# --- Configurações Iniciais ---
WIDTH = 1250  # Largura da tela
HEIGHT = 700  # Altura da tela
TITLE = "Aventura"

# --- Variáveis Globais de Jogo ---
ESTADO_DO_JOGO = 'MENU'  # 'MENU', 'JOGANDO', 'PAUSE', 'FIM_DE_JOGO', 'VITORIA'
FASE_ATUAL = 1
PONTUACAO = 0
SOM_LIGADO = True
INVENTARIO = []
mensagem_feedback = ""
mensagem_tempo = 0
destino_movimento = None
animation_frame = 0  # Contador para animação

# --- Elementos da Tela ---
try:
    botao_iniciar = Actor('iniciar_jogo', (WIDTH // 2, HEIGHT // 2))
    print("Imagem 'iniciar_jogo.png' carregada com sucesso.")
except Exception as e:
    print(f"Erro ao carregar 'iniciar_jogo.png': {e}")
    botao_iniciar = Actor('__missing__', (WIDTH // 2, HEIGHT // 2))  
try:
    icone_som = Actor('som_on', (WIDTH - 50, 50))  
    print("Imagem 'som_on.png' carregada com sucesso.")
except Exception as e:
    print(f"Erro ao carregar 'som_on.png': {e}")
    icone_som = Actor('__missing__', (WIDTH - 50, 50))  
try:
    homem = Actor('homem_parado', (100, 500))
    print("Imagem 'homem_parado.png' carregada com sucesso.")
except Exception as e:
    print(f"Erro ao carregar 'homem_parado.png': {e}")
    homem = Actor('__missing__', (100, 500))  
HOMEM_VELOCIDADE = 5

# Posições específicas por fase, incluindo objetos perigosos e chaves falsas
POSICOES_FASE = {
    1: {
        'chave': (300, 650),
        'porta': (1200, 200),
        'perigo1': (300, 100),  
        'perigo2': (1100, 200),  
        'perigo3': (200, 600),  
        'perigo4': (650, 400),  
        'perigo5': (1100, 600),  
        'chave_falsa1': (400, 50),  
        'chave_falsa2': (1200, 650),  
    },
    2: {
        'livro': (250, 50),
        'baú': (1200, 650),
        'perigo1': (250, 150),  
        'perigo2': (1050, 150),  
        'perigo3': (300, 600),  
        'perigo4': (1050, 650),  
        'chave_falsa1': (400, 650),  
        'chave_falsa2': (1150, 150),  
    },
}

# Objetos de Interação
objetos_interacao = []
try:
    # Fase 1: Chave, Porta, Perigos e Chaves Falsas
    objetos_interacao.append({'nome': 'chave', 'actor': Actor('objeto1_fase1', POSICOES_FASE[1]['chave']), 'fase': 1, 'interagido': False, 'acao': 'pegar'})
    objetos_interacao.append({'nome': 'porta', 'actor': Actor('objeto2_fase1', POSICOES_FASE[1]['porta']), 'fase': 1, 'interagido': False, 'acao': 'abrir'})
    objetos_interacao.append({'nome': 'perigo1', 'actor': Actor('perigo', POSICOES_FASE[1]['perigo1']), 'fase': 1, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'perigo2', 'actor': Actor('perigo', POSICOES_FASE[1]['perigo2']), 'fase': 1, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'perigo3', 'actor': Actor('perigo', POSICOES_FASE[1]['perigo3']), 'fase': 1, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'perigo4', 'actor': Actor('perigo', POSICOES_FASE[1]['perigo4']), 'fase': 1, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'perigo5', 'actor': Actor('perigo', POSICOES_FASE[1]['perigo4']), 'fase': 1, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'chave_falsa1', 'actor': Actor('chave_falsa', POSICOES_FASE[1]['chave_falsa1']), 'fase': 1, 'interagido': False, 'acao': 'falsa'})
    objetos_interacao.append({'nome': 'chave_falsa2', 'actor': Actor('chave_falsa', POSICOES_FASE[1]['chave_falsa2']), 'fase': 1, 'interagido': False, 'acao': 'falsa'})
    # Fase 2: Livro, Baú, Perigos e Chaves Falsas
    objetos_interacao.append({'nome': 'livro', 'actor': Actor('objeto1_fase2', POSICOES_FASE[2]['livro']), 'fase': 2, 'interagido': False, 'acao': 'pegar'})
    objetos_interacao.append({'nome': 'baú', 'actor': Actor('objeto2_fase2', POSICOES_FASE[2]['baú']), 'fase': 2, 'interagido': False, 'acao': 'abrir'})
    objetos_interacao.append({'nome': 'perigo1', 'actor': Actor('perigo', POSICOES_FASE[2]['perigo1']), 'fase': 2, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'perigo2', 'actor': Actor('perigo', POSICOES_FASE[2]['perigo2']), 'fase': 2, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'perigo3', 'actor': Actor('perigo', POSICOES_FASE[2]['perigo3']), 'fase': 2, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'perigo4', 'actor': Actor('perigo', POSICOES_FASE[2]['perigo4']), 'fase': 2, 'interagido': False, 'acao': 'morrer'})
    objetos_interacao.append({'nome': 'chave_falsa1', 'actor': Actor('chave_falsa', POSICOES_FASE[2]['chave_falsa1']), 'fase': 2, 'interagido': False, 'acao': 'falsa'})
    objetos_interacao.append({'nome': 'chave_falsa2', 'actor': Actor('chave_falsa', POSICOES_FASE[2]['chave_falsa2']), 'fase': 2, 'interagido': False, 'acao': 'falsa'})
    print("Imagens dos objetos de interação carregadas com sucesso.")
except Exception as e:
    print(f"Erro ao carregar imagens de objetos: {e}")

# --- Funções de Som ---
def tocar_som(nome):
    global SOM_LIGADO
    if SOM_LIGADO:
        try:
            sound = getattr(sounds, nome, None)
            if sound:
                sound.play()
                print(f"Som '{nome}.wav' tocado com sucesso.")
            else:
                print(f"Som '{nome}' não encontrado.")
        except Exception as e:
            print(f"Erro ao tocar som '{nome}': {e}")

def alternar_som():
    global SOM_LIGADO
    SOM_LIGADO = not SOM_LIGADO
    try:
        icone_som.image = 'som_on' if SOM_LIGADO else 'som_off'
        print(f"Ícone de som alterado para {'som_on' if SOM_LIGADO else 'som_off'}.")
    except Exception as e:
        print(f"Erro ao mudar ícone de som: {e}")

# --- Lógica de Fases e Pontuação ---
def iniciar_jogo():
    global ESTADO_DO_JOGO, FASE_ATUAL, PONTUACAO, INVENTARIO, mensagem_feedback, mensagem_tempo, destino_movimento, animation_frame
    ESTADO_DO_JOGO = 'JOGANDO'
    FASE_ATUAL = 1
    PONTUACAO = 0
    INVENTARIO = []
    mensagem_feedback = ""
    mensagem_tempo = 0
    destino_movimento = None
    animation_frame = 0
    homem.pos = (100, 500)
    reiniciar_objetos_fase(FASE_ATUAL)

def proxima_fase():
    global FASE_ATUAL, ESTADO_DO_JOGO, PONTUACAO
    FASE_ATUAL += 1
    PONTUACAO += 100
    if FASE_ATUAL > 2:
        ESTADO_DO_JOGO = 'VITORIA'
        tocar_som('vitoria')
    else:
        homem.pos = (100, 500)
        reiniciar_objetos_fase(FASE_ATUAL)
        mostrar_mensagem(f"Fase {FASE_ATUAL} iniciada!")

def reiniciar_objetos_fase(fase):
    for obj in objetos_interacao:
        if obj['fase'] == fase:
            obj['interagido'] = False
            if fase in POSICOES_FASE and obj['nome'] in POSICOES_FASE[fase]:
                obj['actor'].pos = POSICOES_FASE[fase][obj['nome']]

def adicionar_pontos(valor):
    global PONTUACAO
    PONTUACAO += valor
    if PONTUACAO < 0:
        PONTUACAO = 0  # Evita pontuação negativa

def fim_de_jogo(mensagem):
    global ESTADO_DO_JOGO
    ESTADO_DO_JOGO = 'FIM_DE_JOGO'
    mostrar_mensagem(mensagem)
    tocar_som('explosao')

def mostrar_mensagem(msg):
    global mensagem_feedback, mensagem_tempo
    mensagem_feedback = msg
    mensagem_tempo = 60

# --- Lógica de Interação ---
def mover_homem_para(pos):
    global destino_movimento
    x, y = pos
    x = max(0, min(x, WIDTH))
    y = max(0, min(y, HEIGHT))
    for obj in objetos_interacao:
        if obj['fase'] == FASE_ATUAL and not obj['interagido'] and obj['actor'].collidepoint((x, y)):
            if obj['acao'] == 'morrer':
                fim_de_jogo("Você encostou em um objeto perigoso!")
                return
            else:
                mostrar_mensagem("Não pode mover para um objeto!")
                return
    destino_movimento = (x, y)
    tocar_som('andar')

def interagir(objeto):
    global PONTUACAO
    if objeto['nome'] == 'chave' and FASE_ATUAL == 1 and not objeto['interagido']:
        PONTUACAO += 50
        objeto['interagido'] = True
        INVENTARIO.append('chave')
        tocar_som('pegar')
        objeto['actor'].pos = (-100, -100)
        mostrar_mensagem("Pegou a chave!")
    elif objeto['nome'] == 'porta' and FASE_ATUAL == 1:
        if 'chave' in INVENTARIO:
            PONTUACAO += 100
            objeto['interagido'] = True
            proxima_fase()
            mostrar_mensagem("Porta aberta! Próxima fase!")
        else:
            mostrar_mensagem("A porta está trancada!")
            tocar_som('erro')
    elif objeto['nome'] == 'livro' and FASE_ATUAL == 2 and not objeto['interagido']:
        PONTUACAO += 50
        objeto['interagido'] = True
        INVENTARIO.append('livro')
        tocar_som('pegar')
        objeto['actor'].pos = (-100, -100)
        mostrar_mensagem("Pegou o livro!")
    elif objeto['nome'] == 'baú' and FASE_ATUAL == 2:
        if 'livro' in INVENTARIO:
            PONTUACAO += 100
            objeto['interagido'] = True
            proxima_fase()
            mostrar_mensagem("Baú aberto! Próxima fase!")
        else:
            mostrar_mensagem("O baú está trancado!")
            tocar_som('erro')
    elif objeto['acao'] == 'morrer':
        fim_de_jogo("Você encostou em um objeto perigoso!")
    elif objeto['acao'] == 'falsa':
        PONTUACAO -= 10  
        adicionar_pontos(0)  
        mostrar_mensagem("Chave falsa! Tente novamente!")
        tocar_som('erro')

# --- Funções Pygame Zero ---
def update(dt):
    global mensagem_tempo, destino_movimento, animation_frame
    if mensagem_tempo > 0:
        mensagem_tempo -= 1
    if ESTADO_DO_JOGO == 'JOGANDO' and destino_movimento:
        x_destino, y_destino = destino_movimento
        if abs(homem.x - x_destino) > HOMEM_VELOCIDADE:
            if homem.x < x_destino:
                homem.x += HOMEM_VELOCIDADE
            else:
                homem.x -= HOMEM_VELOCIDADE
        else:
            homem.x = x_destino
        if abs(homem.y - y_destino) > HOMEM_VELOCIDADE:
            if homem.y < y_destino:
                homem.y += HOMEM_VELOCIDADE
            else:
                homem.y -= HOMEM_VELOCIDADE
        else:
            homem.y = y_destino
        # Verificar colisão com objetos perigosos durante o movimento
        for obj in objetos_interacao:
            if obj['fase'] == FASE_ATUAL and not obj['interagido'] and obj['acao'] == 'morrer' and homem.colliderect(obj['actor']):
                fim_de_jogo("Você encostou em um objeto perigoso!")
                destino_movimento = None
                return
        if homem.distance_to(destino_movimento) < HOMEM_VELOCIDADE:
            destino_movimento = None
            try:
                homem.image = 'homem_parado'
                print("Imagem 'homem_parado.png' carregada com sucesso.")
            except Exception as e:
                print(f"Erro ao carregar 'homem_parado.png': {e}")
        else:
            animation_frame += dt * 10  
            frame = int(animation_frame) % 2
            try:
                homem.image = f'homem_andando_{frame + 1}'
                print(f"Imagem 'homem_andando_{frame + 1}.png' carregada com sucesso.")
            except Exception as e:
                print(f"Erro ao carregar 'homem_andando_{frame + 1}.png': {e}")

def draw():
    screen.clear()
    print(f"Estado atual: {ESTADO_DO_JOGO}, Fase: {FASE_ATUAL}")
    if ESTADO_DO_JOGO == 'MENU':
        try:
            screen.blit('inicio', (0, 0))  # Fundo do menu
            print("Fundo 'inicio.png' carregado com sucesso.")
        except Exception as e:
            print(f"Erro ao carregar 'inicio.png': {e}")
            screen.fill((0, 0, 0))  
        botao_iniciar.draw()
        # screen.draw.text("Clique para Iniciar", center=(WIDTH // 2, HEIGHT // 2 + 50), fontsize=30, color="yellow")  # Centralizado, comentado
        icone_som.draw()
    elif ESTADO_DO_JOGO == 'JOGANDO':
        try:
            screen.blit(f'fundo_fase{FASE_ATUAL}', (0, 0))
            print(f"Fundo 'fundo_fase{FASE_ATUAL}.png' carregado com sucesso.")
        except Exception as e:
            print(f"Erro ao carregar 'fundo_fase{FASE_ATUAL}.png': {e}")
            screen.fill((50, 50, 100))
        screen.draw.text(f"FASE {FASE_ATUAL}", (10, 10), fontsize=30, color="white")
        for obj in objetos_interacao:
            if obj['fase'] == FASE_ATUAL and not obj['interagido']:
                obj['actor'].draw()
        homem.draw()
        screen.draw.text(f"Pontos: {PONTUACAO}", (10, 50), fontsize=30, color="yellow")
        screen.draw.text(f"Inventário: {', '.join(INVENTARIO)}", (10, 90), fontsize=30, color="cyan")
        if mensagem_tempo > 0:
            screen.draw.text(mensagem_feedback, (WIDTH // 2 - 100, HEIGHT - 50), fontsize=30, color="red")
        icone_som.draw()
    elif ESTADO_DO_JOGO == 'PAUSE':
        screen.fill((0, 0, 50))
        screen.draw.text("PAUSADO", (WIDTH // 2 - 100, HEIGHT // 2), fontsize=60, color="white")
        screen.draw.text("Pressione A para continuar", (WIDTH // 2 - 150, HEIGHT // 2 + 50), fontsize=30, color="yellow")
        icone_som.draw()
    elif ESTADO_DO_JOGO == 'FIM_DE_JOGO':
        screen.fill((100, 0, 0))
        screen.draw.text("FIM DE JOGO!", (WIDTH // 2 - 150, HEIGHT // 2), fontsize=60, color="white")
        screen.draw.text(f"Pontuação Final: {PONTUACAO}", (WIDTH // 2 - 150, HEIGHT // 2 + 70), fontsize=40, color="yellow")
        screen.draw.text("Reiniciar", (WIDTH // 2 - 50, HEIGHT // 2 + 120), fontsize=30, color="cyan")
        icone_som.draw()
    elif ESTADO_DO_JOGO == 'VITORIA':
        screen.fill((0, 100, 0))
        screen.draw.text("VITÓRIA!", (WIDTH // 2 - 100, HEIGHT // 2), fontsize=60, color="white")
        screen.draw.text(f"Pontuação Final: {PONTUACAO}", (WIDTH // 2 - 150, HEIGHT // 2 + 70), fontsize=40, color="yellow")
        screen.draw.text("Reiniciar", (WIDTH // 2 - 50, HEIGHT // 2 + 120), fontsize=30, color="cyan")
        icone_som.draw()

def on_mouse_down(pos):
    global ESTADO_DO_JOGO
    if icone_som.collidepoint(pos):
        alternar_som()
        return
    if ESTADO_DO_JOGO == 'MENU':
        if botao_iniciar.collidepoint(pos):
            iniciar_jogo()
    elif ESTADO_DO_JOGO == 'JOGANDO':
        clicou_objeto = False
        for obj in objetos_interacao:
            if obj['fase'] == FASE_ATUAL and obj['actor'].collidepoint(pos) and not obj['interagido']:
                interagir(obj)
                clicou_objeto = True
                break
        if not clicou_objeto:
            mover_homem_para(pos)
    elif ESTADO_DO_JOGO in ('FIM_DE_JOGO', 'VITORIA'):
        if Rect(WIDTH // 2 - 100, HEIGHT // 2 + 120, 200, 50).collidepoint(pos):
            iniciar_jogo()

def on_key_down(key):
    global ESTADO_DO_JOGO
    if ESTADO_DO_JOGO == 'JOGANDO' and key == keys.P:
        ESTADO_DO_JOGO = 'PAUSE'
        print("Jogo pausado com tecla P.")
    elif ESTADO_DO_JOGO == 'PAUSE' and key == keys.A:
        ESTADO_DO_JOGO = 'JOGANDO'
        print("Jogo continuado com tecla A.")

pgzrun.go()