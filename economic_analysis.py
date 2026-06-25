from models import ShipHold
from data_generator import generate_random_containers
from algorithms.maxrects import maxrects_3d
from algorithms.first_fit import first_fit_decreasing

def economic_impact_report():
    WIDTH = 2.44 * 10  
    HEIGHT = 2.59 * 8  
    LENGTH = 12.19 * 6 
    
    HOLD_DIMS = (WIDTH, HEIGHT, LENGTH)
    TOTAL_VOLUME = WIDTH * HEIGHT * LENGTH
    FREIGHT_RATE_PER_TEU = 3500  
    
    print("="*80)
    print(f"{'ANÁLISE DE IMPACTO ECONÔMICO: NAVIO CLASSE PANAMAX (SETOR)':^80}")
    print("="*80)
    print(f"Dimensões do Setor do Navio: {WIDTH:.1f}m x {HEIGHT:.1f}m x {LENGTH:.1f}m")
    print(f"Capacidade Volumétrica Total: {TOTAL_VOLUME:.2f} m³")
    print(f"Taxa de Frete Média Considerada: U$ {FREIGHT_RATE_PER_TEU:,.2f} por TEU")
    print("-" * 80)

    n_containers = 800
    container_pool = generate_random_containers(n=n_containers, seed=42)

    hold_ff = ShipHold(*HOLD_DIMS)
    hold_mr = ShipHold(*HOLD_DIMS)

    print("Calculando otimização para cenário industrial...")
    count_ff = first_fit_decreasing(hold_ff, container_pool, step=1.0)
    count_mr = maxrects_3d(hold_mr, container_pool)

    def calculate_revenue(hold):
        rev = 0
        for c in hold.containers:
            teu_value = 1 if c.length < 10 else 2 
            rev += teu_value * FREIGHT_RATE_PER_TEU
        return rev

    rev_ff = calculate_revenue(hold_ff)
    rev_mr = calculate_revenue(hold_mr)
    profit_diff = rev_mr - rev_ff

    print("\n" + "-"*80)
    print(f"{'MÉTRICA':<30} | {'FIRST FIT':<20} | {'MAXRECTS 3D':<20}")
    print("-" * 80)
    print(f"{'Itens Embarcados':<30} | {count_ff:<20} | {count_mr:<20}")
    print(f"{'Ocupação Volumétrica':<30} | {hold_ff.occupancy_rate:<19.2f}% | {hold_mr.occupancy_rate:<19.2f}%")
    print(f"{'Receita Estimada (U$)':<30} | U$ {rev_ff:<17,.2f} | U$ {rev_mr:<17,.2f}")
    print("-" * 80)
    
    print(f"\n>>> GANHO FINANCEIRO LÍQUIDO: U$ {profit_diff:,.2f} por viagem nesse setor.")
    annual_gain = profit_diff * 12 * 10
    print(f">>> PROJEÇÃO DE GANHO ANUAL (FROTAS): U$ {annual_gain:,.2f}")
    
    print("\n" + "="*80)
    print("CONCLUSÃO PARA APRESENTAÇÃO:")
    print(f"A transição para o algoritmo MaxRects 3D representa um aumento de {(hold_mr.occupancy_rate - hold_ff.occupancy_rate):.1f}%")
    print("na eficiência de espaço, o que se traduz diretamente em milhões de dólares.")
    print("="*80)

if __name__ == "__main__":
    economic_impact_report()
