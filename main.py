import time
import copy
import os
from models import ShipHold
from data_generator import generate_random_containers
from algorithms.first_fit import first_fit_decreasing
from algorithms.maxrects import maxrects_3d
from visualization import plot_ship_hold

def run_experiment(num_containers, hold_dims, save_plots=False, debug_evolution=False):
    width, height, length = hold_dims
    container_pool = generate_random_containers(n=num_containers, seed=42)
    
    results = {}

    # Teste Algoritmo 1: First Fit
    hold_ff = ShipHold(width, height, length)
    containers_ff = copy.deepcopy(container_pool)
    start = time.time()
    count_ff = first_fit_decreasing(hold_ff, containers_ff, debug_plots=debug_evolution)
    time_ff = time.time() - start
    cg_ff = hold_ff.center_of_gravity
    
    results['First Fit'] = {
        'count': count_ff,
        'occupancy': hold_ff.occupancy_rate,
        'time': time_ff,
        'cg_height': cg_ff[1],
        'hold': hold_ff
    }

    # Teste Algoritmo 2: MaxRects
    hold_mr = ShipHold(width, height, length)
    containers_mr = copy.deepcopy(container_pool)
    start = time.time()
    count_mr = maxrects_3d(hold_mr, containers_mr, debug_plots=debug_evolution)
    time_mr = time.time() - start
    cg_mr = hold_mr.center_of_gravity

    results['MaxRects 3D'] = {
        'count': count_mr,
        'occupancy': hold_mr.occupancy_rate,
        'time': time_mr,
        'cg_height': cg_mr[1],
        'hold': hold_mr
    }

    if save_plots:
        base_dir = "RELATORIO_FINAL/01_Comparacao_Base"
        os.makedirs(base_dir, exist_ok=True)
        plot_ship_hold(hold_ff, f"First Fit Final - {num_containers} itens", f"{base_dir}/ff_final_cheio.png")
        plot_ship_hold(hold_mr, f"MaxRects Final - {num_containers} itens", f"{base_dir}/mr_final_cheio.png")

    return results

def main():
    WIDTH = 2.44 * 6
    HEIGHT = 2.59 * 5
    LENGTH = 6.06 * 6
    HOLD_DIMS = (WIDTH, HEIGHT, LENGTH)

    stress_tests = [50, 150, 300]
    
    print("="*80)
    print(f"{'TESTE DE ESTRESSE E ESTABILIDADE':^80}")
    print("="*80)
    print(f"{'N Itens':<8} | {'Algoritmo':<15} | {'Ocupação %':<12} | {'Tempo (s)':<10} | {'CG Alt (m)':<10}")
    print("-" * 80)

    for n in stress_tests:
        res = run_experiment(n, HOLD_DIMS, save_plots=False)
        for alg, data in res.items():
            print(f"{n:<8} | {alg:<15} | {data['occupancy']:<12.2f} | {data['time']:<10.4f} | {data['cg_height']:<10.2f}")
        print("-" * 80)

def run_comparison():
    WIDTH = 2.44 * 6
    HEIGHT = 2.59 * 5
    LENGTH = 6.06 * 6
    HOLD_DIMS = (WIDTH, HEIGHT, LENGTH)

    import shutil
    if os.path.exists("RELATORIO_FINAL"):
        shutil.rmtree("RELATORIO_FINAL")
    os.makedirs("RELATORIO_FINAL", exist_ok=True)

    res = run_experiment(150, HOLD_DIMS, save_plots=True, debug_evolution=True)
    return res['First Fit']['hold'], res['MaxRects 3D']['hold']

if __name__ == "__main__":
    main()
