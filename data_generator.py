import random
from models import Container

# Dimensões ISO em metros
ISO_CONTAINERS = {
    "20ft_Standard": {"width": 2.44, "height": 2.59, "length": 6.06, "weight_range": (2000, 24000)},
    "40ft_Standard": {"width": 2.44, "height": 2.59, "length": 12.19, "weight_range": (4000, 26000)},
    "40ft_HighCube": {"width": 2.44, "height": 2.90, "length": 12.19, "weight_range": (4000, 26000)},
}

def generate_random_containers(n=50, seed=42):
    """
    Gera uma lista de n contêineres baseados em tipos ISO aleatórios.
    """
    if seed is not None:
        random.seed(seed)
    
    container_list = []
    types = list(ISO_CONTAINERS.keys())
    
    for i in range(n):
        c_type = random.choice(types)
        dims = ISO_CONTAINERS[c_type]
        weight = random.uniform(*dims["weight_range"])
        
        container = Container(
            width=dims["width"],
            height=dims["height"],
            length=dims["length"],
            weight=round(weight, 2),
            label=f"{c_type}_{i}"
        )
        container_list.append(container)
        
    return container_list
