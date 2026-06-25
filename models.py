import os
try:
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    import numpy as np
    VISUALIZATION_AVAILABLE = True
except ImportError:
    VISUALIZATION_AVAILABLE = False

class Container:
    def __init__(self, width, height, length, weight=0, label="Container"):
        """
        Representa um contêiner individual.
        Dimensões: width (x), height (y), length (z)
        """
        self.width = width
        self.height = height
        self.length = length
        self.weight = weight
        self.label = label
        
        # Posição (coordenada do canto frontal-inferior-esquerdo)
        self.x = 0
        self.y = 0
        self.z = 0

    @property
    def volume(self):
        return self.width * self.height * self.length

    def set_position(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def get_corners(self):
        """Retorna as coordenadas dos 8 vértices do contêiner."""
        return [
            (self.x, self.y, self.z),
            (self.x + self.width, self.y, self.z),
            (self.x + self.width, self.y + self.height, self.z),
            (self.x, self.y + self.height, self.z),
            (self.x, self.y, self.z + self.length),
            (self.x + self.width, self.y, self.z + self.length),
            (self.x + self.width, self.y + self.height, self.z + self.length),
            (self.x, self.y + self.height, self.z + self.length)
        ]

    def intersects(self, other):
        """Verifica se este contêiner se sobrepõe a outro."""
        return not (
            self.x + self.width <= other.x or
            other.x + other.width <= self.x or
            self.y + self.height <= other.y or
            other.y + other.height <= self.y or
            self.z + self.length <= other.z or
            other.z + other.length <= self.z
        )

class ShipHold:
    def __init__(self, width, height, length):
        """
        Representa o porão do navio.
        Dimensões: width (x), height (y), length (z)
        """
        self.width = width
        self.height = height
        self.length = length
        self.containers = []

    @property
    def total_volume(self):
        return self.width * self.height * self.length

    @property
    def used_volume(self):
        return sum(c.volume for c in self.containers)

    @property
    def occupancy_rate(self):
        if self.total_volume == 0:
            return 0
        return (self.used_volume / self.total_volume) * 100

    @property
    def center_of_gravity(self):
        """
        Calcula o centro de gravidade (X, Y, Z) da carga.
        Y representa a altura; quanto mais baixo, mais estável o navio.
        """
        if not self.containers:
            return (0, 0, 0)
        
        total_weight = sum(c.weight for c in self.containers)
        if total_weight == 0:
            return (self.width/2, 0, self.length/2)

        cg_x = sum((c.x + c.width/2) * c.weight for c in self.containers) / total_weight
        cg_y = sum((c.y + c.height/2) * c.weight for c in self.containers) / total_weight
        cg_z = sum((c.z + c.length/2) * c.weight for c in self.containers) / total_weight
        
        return (round(cg_x, 2), round(cg_y, 2), round(cg_z, 2))

    def can_fit(self, container, x, y, z):
        """Verifica se o contêiner cabe na posição (x,y,z) sem sair dos limites e sem colisões."""
        # Checa limites do porão
        if (x + container.width > self.width or
            y + container.height > self.height or
            z + container.length > self.length):
            return False
        
        # Checa colisão com outros contêineres
        temp_container = Container(container.width, container.height, container.length)
        temp_container.set_position(x, y, z)
        
        for other in self.containers:
            if temp_container.intersects(other):
                return False
        
        return True

    def add_container(self, container, x, y, z):
        """Adiciona um contêiner ao porão na posição especificada."""
        if self.can_fit(container, x, y, z):
            container.set_position(x, y, z)
            self.containers.append(container)
            return True
        return False
