import os
try:
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    import numpy as np
    VISUALIZATION_AVAILABLE = True
except ImportError:
    VISUALIZATION_AVAILABLE = False

# Mapeamento de cores por tipo de contêiner
COLOR_MAP = {
    "20ft_Standard": "royalblue",
    "40ft_Standard": "forestgreen",
    "40ft_HighCube": "orange",
    "Default": "gray"
}

def plot_ship_hold(ship_hold, title="Disposição de Carga", save_path=None):
    if not VISUALIZATION_AVAILABLE:
        print("\n[AVISO] Matplotlib ou Numpy não encontrados. A visualização gráfica está desativada.")
        return

    # Criar diretório pai se for um save_path
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)

    fig = plt.figure(figsize=(14, 10))
    ax = fig.add_subplot(111, projection='3d')

    w, h, l = ship_hold.width, ship_hold.height, ship_hold.length

    # 1. Desenhar o Esboço do Navio (Casco e Proa)
    # Linhas do Porão (Wireframe)
    hold_corners = [
        [0, 0, 0], [w, 0, 0], [w, l, 0], [0, l, 0],
        [0, 0, h], [w, 0, h], [w, l, h], [0, l, h]
    ]
    edges = [
        [hold_corners[0], hold_corners[1], hold_corners[2], hold_corners[3], hold_corners[0]],
        [hold_corners[4], hold_corners[5], hold_corners[6], hold_corners[7], hold_corners[4]],
        [hold_corners[0], hold_corners[4]], [hold_corners[1], hold_corners[5]],
        [hold_corners[2], hold_corners[6]], [hold_corners[3], hold_corners[7]]
    ]
    for edge in edges:
        xs, zs, ys = zip(*edge)
        ax.plot(xs, zs, ys, color="black", linewidth=1, alpha=0.3)

    # Esboço da Proa (Triângulo na frente do Z=0)
    proa_ponto = [w/2, -l*0.3, 0] # Ponto à frente do navio
    ax.plot([0, proa_ponto[0], w], [0, proa_ponto[1], 0], [0, 0, 0], color="navy", linewidth=2, alpha=0.5)
    ax.plot([0, proa_ponto[0], w], [0, proa_ponto[1], 0], [h, h, h], color="navy", linewidth=2, alpha=0.5)
    ax.plot([proa_ponto[0], proa_ponto[0]], [proa_ponto[1], proa_ponto[1]], [0, h], color="navy", linewidth=2, alpha=0.5)
    
    # Linhas laterais do casco
    ax.plot([0, 0], [0, l+l*0.1], [h, h], color="navy", linewidth=2, alpha=0.5)
    ax.plot([w, w], [0, l+l*0.1], [h, h], color="navy", linewidth=2, alpha=0.5)
    ax.plot([0, w], [l+l*0.1, l+l*0.1], [h, h], color="navy", linewidth=2, alpha=0.5)

    # 2. Desenhar os Contêineres
    for container in ship_hold.containers:
        x, y, z = container.x, container.y, container.z
        dx, dy, dz = container.width, container.height, container.length
        
        color = COLOR_MAP.get("Default")
        for key in COLOR_MAP:
            if key in container.label:
                color = COLOR_MAP[key]
                break

        vertices = [
            [[x, z, y], [x + dx, z, y], [x + dx, z + dz, y], [x, z + dz, y]], 
            [[x, z, y + dy], [x + dx, z, y + dy], [x + dx, z + dz, y + dy], [x, z + dz, y + dy]], 
            [[x, z, y], [x + dx, z, y], [x + dx, z, y + dy], [x, z, y + dy]], 
            [[x, z + dz, y], [x + dx, z + dz, y], [x + dx, z + dz, y + dy], [x, z + dz, y + dy]], 
            [[x, z, y], [x, z + dz, y], [x, z + dz, y + dy], [x, z, y + dy]], 
            [[x + dx, z, y], [x + dx, z + dz, y], [x + dx, z + dz, y + dy], [x + dx, z, y + dy]] 
        ]

        poly3d = Poly3DCollection(vertices, alpha=0.45, edgecolor='black', facecolors=color, linewidths=0.3)
        ax.add_collection3d(poly3d)

    # 3. Centro de Gravidade
    cg = ship_hold.center_of_gravity
    ax.scatter([cg[0]], [cg[2]], [cg[1]], color='red', s=300, label='CG', marker='X', depthshade=False, zorder=100)

    # Linhas de projeção pontilhadas em vermelho do CG até as paredes do porão para evidenciar a posição
    ax.plot([cg[0], cg[0]], [cg[2], cg[2]], [0, cg[1]], color='red', linestyle='--', linewidth=2, zorder=99) # Projeção Y (altura/chão)
    ax.plot([0, cg[0]], [cg[2], cg[2]], [cg[1], cg[1]], color='red', linestyle='--', linewidth=2, zorder=99) # Projeção X (largura/parede)
    ax.plot([cg[0], cg[0]], [0, cg[2]], [cg[1], cg[1]], color='red', linestyle='--', linewidth=2, zorder=99) # Projeção Z (comprimento/traseira)

    # Etiqueta flutuante destacada com os valores das coordenadas do CG
    ax.text(cg[0], cg[2], cg[1] + 0.6, f"CG ({cg[0]}m, {cg[1]}m, {cg[2]}m)", 
            color='red', fontsize=10, fontweight='bold', zorder=101,
            bbox=dict(facecolor='white', alpha=0.9, edgecolor='red', boxstyle='round,pad=0.3'))


    # Configurações de visualização
    ax.set_xlim(-w*0.2, w*1.2)
    ax.set_ylim(-l*0.4, l*1.2)
    ax.set_zlim(0, h*1.2)
    
    ax.set_xlabel('Largura (X)')
    ax.set_ylabel('Comprimento (Z)')
    ax.set_zlabel('Altura (Y)')

    # Legenda customizada
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='royalblue', lw=4, label='20ft'),
        Line2D([0], [0], color='forestgreen', lw=4, label='40ft'),
        Line2D([0], [0], color='orange', lw=4, label='40ft HC'),
        Line2D([0], [0], marker='X', color='w', markerfacecolor='red', markersize=10, label='CG')
    ]
    ax.legend(handles=legend_elements, loc='upper left', fontsize='small')

    plt.title(f"{title}\nOcupação: {ship_hold.occupancy_rate:.2f}%", fontsize=12, fontweight='bold')
    ax.view_init(elev=25., azim=45)

    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches='tight')
        plt.close(fig)
    else:
        plt.show()
