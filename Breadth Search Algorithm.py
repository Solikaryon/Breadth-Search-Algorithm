#-*- coding: utf-8 -*-
"""
Created on Fri Mar 26 23:19:36 2023
@author: Monjaraz Briseno Luis Fernando
"""

import pygame as pg
import numpy as np

class MapaNode:
    def __init__(self, position, parent=None):
        self.parent = parent
        self.position = position

    def __eq__(self, other):
        return self.position[0] == other.position[0] and self.position[1] == other.position[1]

class breadthSearch:
    def run(self, mapa, start, end):
        # Inversión de coordenadas para compatibilidad con la matriz [cite: 272, 273]
        startNode = MapaNode(start[::-1])
        endNode = MapaNode(end[::-1])
        
        path = []
        cola = [] # Uso de lista como cola [cite: 277]
        cola.append(startNode)
        
        mapaRows, mapaCols = np.shape(mapa)
        visited = np.zeros(mapa.shape)
        
        # Variable para controlar el índice de la cola de forma manual [cite: 285]
        tusiguele = 0 
        
        while tusiguele < len(cola):
            currentNode = cola[tusiguele]
            tusiguele += 1 # Avance en la fila [cite: 291]
            
            if currentNode == endNode:
                break
            
            # Definición de movimientos (8 direcciones o 4 direcciones) [cite: 328, 337]
            # Formato: [fila, columna, costo]
            movements = [
                [-1, -1, 1.4], [0, -1, 1], [1, -1, 1.4],
                [-1, 0, 1],                [1, 0, 1],
                [-1, 1, 1.4],  [0, 1, 1],  [1, 1, 1.4]
            ]
            
            for movement in movements:
                newPosition = [currentNode.position[0] + movement[0], currentNode.position[1] + movement[1]]
                
                # Validaciones de límites del mapa y colisiones [cite: 344-348]
                if newPosition[0] < 0 or newPosition[1] < 0 or newPosition[0] >= mapaRows or newPosition[1] >= mapaCols:
                    continue
                elif visited[newPosition[0]][newPosition[1]] == 1:
                    continue
                elif mapa[newPosition[0]][newPosition[1]] == 0: # Obstáculo
                    continue
                else:
                    adjacentNode = MapaNode(newPosition, currentNode)
                    cola.append(adjacentNode)
                    visited[newPosition[0]][newPosition[1]] = 1
        
        # Reconstrucción del camino desde el final al inicio [cite: 352-355]
        while currentNode is not None:
            path.append(currentNode.position)
            currentNode = currentNode.parent
            
        return path, visited

# --- Configuración de Pygame y Ejecución Principal --- [cite: 357-375]
pg.init()

# Cargamos el mapa
mapaAlg = np.load('mapaProfundidad2.npy')
width, height = mapaAlg.shape

# Colores y fuentes
BLACK = pg.Color('black')
WHITE = pg.Color('white')
GREEN = pg.Color('green')
RED = pg.Color('red')
BLUE = pg.Color('blue')
color_light = (170, 170, 170)
color_dark = (100, 100, 100)

smallfont = pg.font.SysFont('comicsans', 30)
text = smallfont.render('Search', True, RED)

tile_size = 10
topPadding = 50

# Coordenadas de inicio y fin (Mapa 1) [cite: 376-378]
start = [6, 8]
goal = [38, 42]

# Configuración de pantalla
screen = pg.display.set_mode((width * tile_size, height * tile_size + topPadding))
clock = pg.time.Clock()

background = pg.Surface((width * tile_size, height * tile_size))
buttons = pg.Surface((width * tile_size, topPadding))

# Dibujado inicial del mapa [cite: 397-410]
for y in range(0, height):
    for x in range(0, width):
        rect = pg.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
        if mapaAlg[y, x] == 0:
            color = BLACK
        else:
            color = WHITE
            
        if x == start[0] and y == start[1]:
            color = GREEN
        if x == goal[0] and y == goal[1]:
            color = RED
            
        pg.draw.rect(background, color, rect)

# Bucle principal del juego
game_exit = False
search = breadthSearch()

while not game_exit:
    mouse = pg.mouse.get_pos()
    
    for event in pg.event.get():
        if event.type == pg.QUIT:
            game_exit = True
            
        if event.type == pg.MOUSEBUTTONDOWN:
            # Si se hace clic en el botón 'Search' [cite: 422, 423]
            if 10 <= mouse[0] <= 150 and 10 <= mouse[1] <= 40:
                camino, mapavisited = search.run(mapaAlg, start, goal)
                for point in camino:
                    # El camino se dibuja en azul [cite: 426]
                    rect = pg.Rect(point[1] * tile_size, point[0] * tile_size, tile_size, tile_size)
                    pg.draw.rect(background, BLUE, rect)

    # Lógica visual del botón [cite: 427-434]
    if 0 <= mouse[0] <= 140 and 10 <= mouse[1] <= 40:
        pg.draw.rect(buttons, color_light, [10, 10, 140, 30])
    else:
        pg.draw.rect(buttons, color_dark, [10, 10, 140, 30])

    screen.fill((0, 0, 0))
    screen.blit(buttons, (0, 0))
    screen.blit(background, (0, 50))
    screen.blit(text, (10, 10))
    pg.display.flip()
    clock.tick(30)

pg.display.quit()