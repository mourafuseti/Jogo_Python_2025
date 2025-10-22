# Aventura Point-and-Click

Um jogo de aventura em 2D desenvolvido com Pygame Zero, onde o jogador controla um personagem que deve coletar itens (chave ou livro) e evitar obstáculos para progredir por duas fases. O objetivo é abrir uma porta (Fase 1) ou um baú (Fase 2), enfrentando objetos perigosos e chaves falsas que causam penalidades.

## Estrutura do Projeto

```
/home/kali/jogo/
├── jogo.py                # Código principal do jogo
├── images/                # Imagens usadas no jogo
│   ├── inicio.png         # Fundo do menu (1200x1000, cinza)
│   ├── iniciar_jogo.png   # Botão de iniciar (100x100, vermelho)
│   ├── som_on.png         # Ícone de som ligado (100x100, azul)
│   ├── som_off.png        # Ícone de som desligado (100x100, verde)
│   ├── homem_parado.png   # Personagem parado (100x100, amarelo)
│   ├── homem_andando_1.png # Animação de andar 1 (100x100, roxo)
│   ├── homem_andando_2.png # Animação de andar 2 (100x100, laranja)
│   ├── objeto1_fase1.png  # Chave da Fase 1 (100x100, cinza)
│   ├── objeto2_fase1.png  # Porta da Fase 1 (100x100, preto)
│   ├── objeto1_fase2.png  # Livro da Fase 2 (100x100, branco)
│   ├── objeto2_fase2.png  # Baú da Fase 2 (100x100, ciano)
│   ├── fundo_fase1.png    # Fundo da Fase 1 (1200x1000, azul claro)
│   ├── fundo_fase2.png    # Fundo da Fase 2 (1200x1000, verde claro)
│   ├── perigo.png         # Objetos perigosos (100x100, vermelho escuro)
│   ├── chave_falsa.png    # Chaves falsas (100x100, cinza escuro)
├── sounds/                # Arquivos de som
│   ├── andar.wav          # Som ao mover o personagem
│   ├── pular.wav          # Som ao coletar chave/livro
│   ├── morrer.wav         # Som ao falhar (objeto perigoso/chave falsa)
│   ├── vitoria.wav        # Som ao vencer o jogo
├── venv/                  # Ambiente virtual Python (opcional)
```

## Pré-requisitos

- **Sistema operacional**: Kali Linux (ou outro Linux compatível).
- **Python**: Versão 3.6 ou superior.
- **Pygame Zero**: Biblioteca para executar o jogo.
- **ImageMagick**: Para criar imagens de teste.
- **SoX**: Para criar sons de teste.

## Instalação

1. **Crie o diretório do projeto e configure as pastas**:
   ```bash
   mkdir -p /home/kali/jogo/{images,sounds}
   cd /home/kali/jogo
   ```

2. **Instale dependências**:
   ```bash
   sudo apt update
   sudo apt install python3 python3-venv imagemagick sox
   python3 -m venv venv
   source venv/bin/activate
   pip install pgzero
   ```

3. **Crie imagens de teste**:
   ```bash
   convert -size 1200x1000 xc:lightgray /home/kali/jogo/images/inicio.png
   convert -size 100x100 xc:red /home/kali/jogo/images/iniciar_jogo.png
   convert -size 100x100 xc:blue /home/kali/jogo/images/som_on.png
   convert -size 100x100 xc:green /home/kali/jogo/images/som_off.png
   convert -size 100x100 xc:yellow /home/kali/jogo/images/homem_parado.png
   convert -size 100x100 xc:purple /home/kali/jogo/images/homem_andando_1.png
   convert -size 100x100 xc:orange /home/kali/jogo/images/homem_andando_2.png
   convert -size 100x100 xc:gray /home/kali/jogo/images/objeto1_fase1.png
   convert -size 100x100 xc:black /home/kali/jogo/images/objeto2_fase1.png
   convert -size 100x100 xc:white /home/kali/jogo/images/objeto1_fase2.png
   convert -size 100x100 xc:cyan /home/kali/jogo/images/objeto2_fase2.png
   convert -size 1200x1000 xc:lightblue /home/kali/jogo/images/fundo_fase1.png
   convert -size 1200x1000 xc:lightgreen /home/kali/jogo/images/fundo_fase2.png
   convert -size 100x100 xc:darkred /home/kali/jogo/images/perigo.png
   convert -size 100x100 xc:darkgray /home/kali/jogo/images/chave_falsa.png
   ```

4. **Crie sons de teste**:
   ```bash
   sox -n -t wav /home/kali/jogo/sounds/andar.wav synth 1 sine 220
   sox -n -t wav /home/kali/jogo/sounds/pular.wav synth 1 sine 660
   sox -n -t wav /home/kali/jogo/sounds/morrer.wav synth 1 sine 110
   sox -n -t wav /home/kali/jogo/sounds/vitoria.wav synth 1 sine 880
   ```

5. **Ajuste permissões**:
   ```bash
   sudo chown -R kali:kali /home/kali/jogo
   chmod -R 644 /home/kali/jogo/images/*.png
   chmod -R 644 /home/kali/jogo/sounds/*.wav
   chmod 755 /home/kali/jogo/images
   chmod 755 /home/kali/jogo/sounds
   chmod 644 /home/kali/jogo/jogo.py
   chmod 644 /home/kali/jogo/README.md
   ```

6. **Salve o código e o README**:
   - Copie o conteúdo de `jogo.py` (fornecido anteriormente) para `/home/kali/jogo/jogo.py`.
   - Copie este `README.md` para `/home/kali/jogo/README.md`:
     ```bash
     nano /home/kali/jogo/README.md
     ```

## Como Executar

1. Navegue até o diretório do projeto:
   ```bash
   cd /home/kali/jogo
   ```

2. Ative o ambiente virtual:
   ```bash
   source venv/bin/activate
   ```

3. Execute o jogo:
   ```bash
   pgzrun jogo.py
   ```

## Como Jogar

- **Menu Principal**:
  - **Fundo**: `inicio.png` (cinza).
  - Clique no botão vermelho (`iniciar_jogo.png`, centralizado) para começar.
  - Clique no ícone de som (canto superior direito) para ativar/desativar sons de ação.

- **Fase 1**:
  - **Objetivo**: Coletar a chave verdadeira (`objeto1_fase1.png`) e abrir a porta (`objeto2_fase1.png`).
  - **Obstáculos**:
    - 4 objetos perigosos (`perigo.png`, vermelho escuro) nos cantos: (200,200), (1000,200), (200,800), (1000,800). Encostar neles causa game over.
    - 2 chaves falsas (`chave_falsa.png`, cinza escuro) em (600,450) e (700,550). Clicar nelas reduz 10 pontos e exibe "Chave falsa! Tente novamente!" com som `morrer.wav`.
  - **Mecânicas**:
    - Clique na tela para mover o personagem (amarelo quando parado, roxo/laranja ao andar, som `andar.wav`).
    - Clique na chave para coletá-la (+50 pontos, som `pular.wav`).
    - Clique na porta com a chave no inventário para avançar (+100 pontos).

- **Fase 2**:
  - **Objetivo**: Coletar o livro (`objeto1_fase2.png`) e abrir o baú (`objeto2_fase2.png`).
  - **Obstáculos**:
    - 4 objetos perigosos nos cantos: (150,150), (1050,150), (150,850), (1050,850).
    - 2 chaves falsas em (250,400) e (350,500).
  - **Mecânicas**: Similar à Fase 1, com livro e baú.

- **Controles**:
  - **Mouse**: Mover o personagem ou interagir com objetos.
  - **Tecla P**: Pausa o jogo (tela azul escura com "PAUSADO").
  - **Tecla A**: Continua o jogo.
  - **Ícone de som**: Ativa/desativa sons (`andar.wav`, `pular.wav`, `morrer.wav`, `vitoria.wav`).

- **Pontuação**:
  - +50 pontos: Coletar chave (Fase 1) ou livro (Fase 2).
  - +100 pontos: Abrir porta (Fase 1) ou baú (Fase 2).
  - -10 pontos: Interagir com chave falsa.
  - Pontuação não fica negativa.

- **Condições de Fim**:
  - **Game Over**: Encostar em objetos perigosos (tela vermelha, som `morrer.wav`).
  - **Vitória**: Completar as duas fases (tela verde, som `vitoria.wav`).
  - Clique em "Reiniciar" para voltar ao jogo.

## Funcionalidades

- **Fases**: 2 fases com fundos distintos (`fundo_fase1.png`, `fundo_fase2.png`).
- **Objetos Interativos**:
  - Fase 1: Chave, porta, 2 chaves falsas, 4 objetos perigosos.
  - Fase 2: Livro, baú, 2 chaves falsas, 4 objetos perigosos.
- **Inventário**: Exibe itens coletados (chave ou livro).
- **Animação**: Personagem alterna entre `homem_parado.png` e `homem_andando_1.png`/`homem_andando_2.png`.
- **Sons**: Efeitos para mover (`andar.wav`), coletar (`pular.wav`), falhar (`morrer.wav`), vencer (`vitoria.wav`).
- **Pausa**: Tecla P pausa, tecla A continua.
- **Feedback**: Mensagens na tela (ex.: "Chave falsa! Tente novamente!").

## Depuração

Se o jogo não funcionar:
1. **Verifique logs no terminal**:
   - Erros como `Erro ao carregar 'chave_falsa.png'` ou `Erro ao tocar som 'morrer'` indicam arquivos ausentes.
   - Confirme arquivos em `images/` e `sounds/`:
     ```bash
     ls -l /home/kali/jogo/images
     ls -l /home/kali/jogo/sounds
     ```

2. **Teste mínimo**:
   Crie `teste.py` para verificar carregamento de imagens e sons:
   ```python
   import pgzrun

   WIDTH = 1200
   HEIGHT = 1000
   actor = Actor('iniciar_jogo', (WIDTH // 2, HEIGHT // 2))
   chave_falsa = Actor('chave_falsa', (200, 200))

   def draw():
       screen.clear()
       screen.blit('inicio', (0, 0))
       actor.draw()
       chave_falsa.draw()

   def on_mouse_down(pos):
       if actor.collidepoint(pos):
           print("Jogo iniciado!")
       if chave_falsa.collidepoint(pos):
           sounds.morrer.play()
           print("Chave falsa! Tente novamente!")

   pgzrun.go()
   ```
   Execute:
   ```bash
   pgzrun teste.py
   ```

3. **Verifique permissões**:
   ```bash
   ls -l /home/kali/jogo
   ```
   Corrija com:
   ```bash
   sudo chown -R kali:kali /home/kali/jogo
   chmod -R 644 /home/kali/jogo/images/*.png
   chmod -R 644 /home/kali/jogo/sounds/*.wav
   chmod 755 /home/kali/jogo/images
   chmod 755 /home/kali/jogo/sounds
   chmod 644 /home/kali/jogo/jogo.py
   chmod 644 /home/kali/jogo/README.md
   ```

## Contribuição

1. Faça um fork do projeto.
2. Crie uma branch para sua funcionalidade (`git checkout -b feature/nova-funcionalidade`).
3. Commit suas alterações (`git commit -m "Adiciona nova funcionalidade"`).
4. Envie para o repositório remoto (`git push origin feature/nova-funcionalidade`).
5. Abra um Pull Request.

## Notas

- Substitua imagens e sons de teste por arquivos personalizados para melhorar a experiência.
- Para adicionar novas fases ou objetos, edite `POSICOES_FASE` e `objetos_interacao` em `jogo.py`.
- Para suporte, compartilhe logs do terminal e a saída de `ls -l /home/kali/jogo/{images,sounds}`.