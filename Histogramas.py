from pygame import *
import random
import sys

# VARIAVEIS 

# HISOTGRAMA 01

# Primeiro, vou criar uma lista vazia e randomizar 50 numero e colocar nela
lista_numeros = []

for i in range(50):
    lista_numeros.append(random.randint(1, 100))

# Vou estabelcer a quantidade de categorias desse histograma, assim como ver o numero min e max da lista de numeros 
num_cat = 4
num_min = min(lista_numeros)
num_max = max(lista_numeros)
tam_cat = (num_max - num_min) / num_cat # uso o min e max da lista para criar o tamanho da ctegoria (se a faixa vai ser de 10 numeros, por exemplo)
lista_total = [0] * num_cat # crio uma lista vazia e multiplico pelo numero de categorias, criando, nesse histograma, uma lista vazia com 4 zeros

# Lista  aleatoria de cores pra pintar as barras
cores = []
for i in range(num_cat):
    cores.append(
            (random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)))
    
# HISTOGRAMA 02
# VOu fazer a mesma coisa do pirmeiro, só que agora os numeros sao estaticos 
lista_estatica = [100, 120, 130, 120, 150, 100, 160, 200, 190, 110, 115, 125, 135, 170, 130]

num_cat2 = 5
num_min2 = min(lista_estatica)
num_max2 = max(lista_estatica)
tam_cat2 = (num_max2 - num_min2) / num_cat2

lista_total2 = [0] * num_cat2

cores2 = []
for i in range(num_cat2):
    cor = (random.randint(0,255),
        random.randint(0,255),
        random.randint(0,255))
    cores2.append(cor)

# HISTOGRAMA 03

lista_usuario = []

quantidade = int(input("Quantidade de números você quer digitar: "))

for i in range(quantidade):
    numero = int(input("Digite um número: "))
    lista_usuario.append(numero)

num_cat3 = 3
num_min3 = min(lista_usuario)
num_max3 = max(lista_usuario)
tam_cat3 = (num_max3 - num_min3) / num_cat3

lista_total3 = [0] * num_cat3

cores3 = []
for i in range(num_cat3):
    cor = (random.randint(0,255),
        random.randint(0,255),
        random.randint(0,255))
    cores3.append(cor)

# FUNÇÕES

# HISTOGRAMA 01

# Essa função conta quantos números existem em cada categoria
def contabiliza_totais(lista_numeros, lista_total):

    # Para cada número na minha lista
    for i in range(len(lista_numeros)):

        # Coloca o maior valor na última categoria
        if lista_numeros[i] == num_max:
            lista_total[-1] += 1
            continue

        # Para cada faixa/categoria
        for i_cat in range(num_cat):

            # Vou calcular os limites da categoria utilizando o numero minimo
            lim_inf = num_min + i_cat * tam_cat
            lim_sup = lim_inf + tam_cat

            # Verifico se o número pertence a categoria
            if lim_inf <= lista_numeros[i] < lim_sup:
                lista_total[i_cat] += 1
                break

    return lista_total


# Função para desenhar o histograma
def desenhar(window):

    # Crio uma variavel para a altura da janela, e desenho o eixo x e y do histograma
    altura_window = window.get_height()   
    draw.line(window, (0, 0, 0), (100, 500), (800, 500), 3)    
    draw.line(window, (0, 0, 0), (100, 500), (100, 100), 3)

    texto = fonte.render("Histograma 1", True, (0, 0, 0))
    window.blit(texto, (350, 50))

    # Uso esse loop para desenhar cada barra do histograma
    for i in range(len(lista_total)):

        x = 150 + i * 130 # calculo a posicao horizontal da barra, com a primeira estando em x = 150, e a outra a 130 pixels ao lado
        h = lista_total[i] * 15  # calculo a altura da barra, e quanto maior a quantidade de elementos, maior ela fica ( multiplico por 15, como uma escala)

        # desenho a barra
        draw.rect(window, cores[i],(x, altura_window - h - 100, 80, h))

# HISTOGRAMA 02

def contabiliza_totais2(lista_estatica, lista_total2):

    for i in range(len(lista_estatica)):

        if lista_estatica[i] == num_max2:
            lista_total2[-1] += 1
            continue

        for i_cat in range(num_cat2):

            lim_inf = num_min2 + i_cat * tam_cat2
            lim_sup = lim_inf + tam_cat2
            
            if lim_inf <= lista_estatica[i] < lim_sup:
                lista_total2[i_cat] += 1
                break

    return lista_total2

def desenhar_histograma2(window):

    altura_window = window.get_height()   
    draw.line(window, (0, 0, 0), (100, 500), (800, 500), 3)    
    draw.line(window, (0, 0, 0), (100, 500), (100, 100), 3)

    texto = fonte.render("Histograma 2", True, (0, 0, 0))
    window.blit(texto, (350, 50))

    for i in range(len(lista_total2)):

        x = 150 + i * 120
        h = lista_total2[i] * 20

        draw.rect(window, cores2[i],(x, altura_window - h - 100, 60, h))

# HISTOGRAMA 03

def contabiliza_totais3(lista_usuario, lista_total3):

    for i in range(len(lista_usuario)):

        if lista_usuario[i] == num_max3:
            lista_total3[-1] += 1
            continue

        for i_cat in range(num_cat3):

            lim_inf = num_min3 + i_cat * tam_cat3
            lim_sup = lim_inf + tam_cat3
            
            if lim_inf <= lista_usuario[i] < lim_sup:
                lista_total3[i_cat] += 1
                break

    return lista_total3

def desenhar_histograma3(window):

    altura_window = window.get_height()   
    draw.line(window, (0, 0, 0), (100, 500), (800, 500), 3)    
    draw.line(window, (0, 0, 0), (100, 500), (100, 100), 3)

    texto = fonte.render("Histograma 3", True, (0, 0, 0))
    window.blit(texto, (350, 50))
    for i in range(len(lista_total3)):

        x = 150 + i * 150
        h = lista_total3[i] * 20

        draw.rect(window, cores3[i],(x, altura_window - h - 100, 80, h))

#BP

# HISTOGRAMA O1
lista_total = contabiliza_totais(lista_numeros, lista_total)

print("Lista de números:")
print(lista_numeros)

print("Totais por categoria:")
print(lista_total)


# HISTOGRAMA O2
lista_total2 = contabiliza_totais2(lista_estatica, lista_total2)

print("Totais histograma 2:")
print(lista_total2)

# HISTOGRAMA O3
lista_total3 = contabiliza_totais3(lista_usuario, lista_total3)

print("Lista do usuário:")
print(lista_usuario)

print("Totais histograma 3:")
print(lista_total3)

# PYGAME 
init()
fonte = font.SysFont("arial", 28)
window = display.set_mode((900, 600))

rodando = True

while rodando:
    for evento in event.get():

        if evento.type == QUIT:
            quit()
            sys.exit()

    tempo = time.get_ticks()


    window.fill((255, 255, 255))
    if tempo < 3000:
        desenhar(window)
    elif tempo < 6000:
        desenhar_histograma2(window)
    else:
        desenhar_histograma3(window)


    display.update()