# Otimização de Estiva em Navios Porta-Contêineres (3DBPP)

Este repositório contém a implementação e a análise comparativa de dois algoritmos de empacotamento tridimensional de recipientes (*3D Bin Packing Problem* - 3DBPP) aplicados ao problema prático de otimização de plano de estiva em navios porta-contêineres. O objetivo do sistema é arranjar fisicamente contêineres de padrões ISO em um porão tridimensional, maximizando a ocupação volumétrica e garantindo a estabilidade física da embarcação.

O projeto foi desenvolvido como trabalho prático para a disciplina de **Otimização de Sistemas**, modelando um cenário logístico e operacional de alta fidelidade para portos comerciais.

---

## Funcionalidades Principais

*   **Modelagem de Domínio:** Representação física de contêineres padrão ISO baseada no Sistema Internacional de Unidades (metros, toneladas e centímetros).
*   **Cálculo de Estabilidade Física:** Monitoramento dinâmico da altura do **Centro de Gravidade (CG)** vertical da carga para evitar o adernamento lateral (tombamento) do navio.
*   **Algoritmos de Otimização Implementados:**
    1.  **First Fit Decreasing (FFD) Otimizado:** Heurística gulosa tradicional adaptada para 3D e otimizada por meio de uma estratégia de busca em **Pontos Candidatos (Extreme Points)**, reduzindo o tempo de processamento computacional em até 260 vezes em relação a varreduras lineares por grade.
    2.  **MaxRects 3D:** Algoritmo geométrico avançado baseado no gerenciamento dinâmico de subdivisão e consolidação de espaços livres máximos tridimensionais (cuboides residuais), garantindo alta velocidade de processamento e alta densidade de empacotamento.
*   **Visualização Tridimensional:** Plotagens 3D interativas da disposição da carga geradas via `matplotlib` com destaque visual e linhas de mira/crosshair para o Centro de Gravidade.
*   **Análise Científica e Econômica:** Scripts dedicados para testes de estresse estocásticos (desvio padrão) e cálculo de viabilidade financeira de receita em navios de classe Panamax.

---

## Estrutura do Projeto

*   `run_all.py`: Script orquestrador central que executa todas as análises e gera todos os gráficos com um único comando.
*   `models.py`: Implementação das classes fundamentais de domínio (`Container` e `ShipHold`).
*   `data_generator.py`: Gerador de dados estocásticos que cria pools de contêineres com dimensões reais ISO (20ft Standard, 40ft Standard, 40ft High Cube) e pesos realistas.
*   `visualization.py`: Módulo responsável pelas plotagens gráficas em 3D dos porões de navio.
*   `scientific_analysis.py`: Realiza simulações estatísticas (5 iterações para cenários de 50, 150 e 300 contêineres) para analisar tempo e estabilidade de CG vertical.
*   `economic_analysis.py`: Avalia o impacto econômico e a viabilidade financeira (receita estimada por TEU em dólares) de ambos os algoritmos em um porão de grande porte Panamax.
*   `algorithms/`: Subpasta contendo as implementações de `first_fit.py` (FFD com Extreme Points) e `maxrects.py` (MaxRects 3D).
*   `RELATORIO_FINAL/`: Pasta gerada automaticamente onde são salvos os gráficos 3D finais (`ff_final_cheio.png`, `mr_final_cheio.png`) e diagramas de evolução do empacotamento.
*   `requirements.txt`: Lista de dependências Python necessárias para executar o projeto.

---

## 🛠️ Instalação e Execução

### Pré-requisitos
*   Python 3.8 ou superior instalado.
*   (Recomendado) Criação de um ambiente virtual para isolamento de dependências.

### Passo a Passo

1.  **Crie e ative o ambiente virtual (venv):**
    *   No Linux/macOS:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```
    *   No Windows:
        ```bash
        python -m venv venv
        venv\Scripts\activate
        ```

2.  **Instale as dependências necessárias:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Execute o pipeline completo de simulações e relatórios:**
    ```bash
    python3 run_all.py
    ```

Após a execução, o terminal exibirá as tabelas comparativas de ocupação e estabilidade, a projeção financeira anual de receita operacional e salvará os gráficos e plotagens 3D do porão carregado no diretório `RELATORIO_FINAL/`.

---

## 📚 Fundamentação Teórica e Artigo Científico

O embasamento conceitual completo do projeto, juntamente com a revisão bibliográfica de trabalhos recentes publicados em periódicos científicos internacionais (2023–2025) e a análise crítica detalhada dos resultados simulados, pode ser lido no arquivo pdf (artigo).
