import sys
from scientific_analysis import run_scientific_benchmark
from economic_analysis import economic_impact_report
from main import run_comparison as run_base_comparison

def main():
    print("\n" + "="*80)
    print(f"{'SISTEMA INTEGRADO DE OTIMIZAÇÃO DE ESTIVA (3DBPP)':^80}")
    print("="*80)
    print("Iniciando bateria completa de testes e análises...\n")

    print("[1/3] EXECUTANDO COMPARAÇÃO BASE E GERANDO GRÁFICOS...")
    hold_ff, hold_mr = run_base_comparison()
    
    print("\n[2/3] EXECUTANDO BENCHMARK CIENTÍFICO (ESTATÍSTICAS)...")
    run_scientific_benchmark()

    print("\n[3/3] EXECUTANDO ANÁLISE DE VIABILIDADE ECONÔMICA (PANAMAX)...")
    economic_impact_report()

    print("\n" + "="*80)
    print(f"{'PROCESSO CONCLUÍDO COM SUCESSO':^80}")
    print("="*80)
    print("1. Relatórios detalhados exibidos acima.")
    print("2. Gráficos organizados na pasta 'RELATORIO_FINAL/'.")
    print("3. Referências técnicas disponíveis em 'REFERENCIAS.md'.")
    print("="*80)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProcesso interrompido pelo usuário.")
        sys.exit(0)
