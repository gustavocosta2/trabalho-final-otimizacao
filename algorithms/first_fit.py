from models import ShipHold, Container
from visualization import plot_ship_hold

def first_fit_decreasing(ship_hold, containers, step=0.5, debug_plots=False, output_dir="RELATORIO_FINAL/02_Evolucao_FirstFit"):
    """
    Implementação do algoritmo First Fit Decreasing para 3DBPP com snapshots organizados.
    Utiliza pontos candidatos (Extreme Points) para eficiência e exatidão posicional.
    """
    sorted_containers = sorted(containers, key=lambda c: c.volume, reverse=True)
    
    packed_count = 0
    total_to_pack = len(sorted_containers)
    milestones = {
        int(total_to_pack * 0.25): "1_25_porcento",
        int(total_to_pack * 0.50): "2_50_porcento",
        int(total_to_pack * 0.75): "3_75_porcento",
        int(total_to_pack * 1.00): "4_100_porcento"
    }

    for i, container in enumerate(sorted_containers):
        if container.volume > (ship_hold.total_volume - ship_hold.used_volume):
            continue

        # Gerar pontos candidatos com base nas posições dos contêineres já inseridos
        candidate_points = [(0, 0, 0)]
        for c in ship_hold.containers:
            candidate_points.append((c.x + c.width, c.y, c.z))
            candidate_points.append((c.x, c.y + c.height, c.z))
            candidate_points.append((c.x, c.y, c.z + c.length))

        # Filtrar pontos que excedem os limites do porão (otimização prévia)
        valid_candidates = []
        for x, y, z in set(candidate_points):
            if x + container.width <= ship_hold.width and \
               y + container.height <= ship_hold.height and \
               z + container.length <= ship_hold.length:
                valid_candidates.append((x, y, z))

        # Ordenar os pontos válidos: menor altura (Y) primeiro para estabilidade física do navio,
        # depois menor Z (comprimento/traseira), depois menor X (largura/lateral)
        valid_candidates.sort(key=lambda p: (p[1], p[2], p[0]))

        placed = False
        for x, y, z in valid_candidates:
            if ship_hold.add_container(container, x, y, z):
                placed = True
                packed_count += 1
                
                if debug_plots and packed_count in milestones:
                    label = milestones[packed_count]
                    plot_ship_hold(ship_hold, f"FF Evolução - {label}", f"{output_dir}/passo_{label}.png")
                break
    
    return packed_count

