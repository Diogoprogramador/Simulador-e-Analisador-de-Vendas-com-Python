import csv
import os
import random
from datetime import datetime, timedelta
from collections import defaultdict
import matplotlib.pyplot as plt
import seaborn as sns

# Configuração de estilo dos gráficos
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 12, 'figure.figsize': (10, 6)})

# Configurações de caminhos
PASTA_SAIDA = '/home/diogo/Documentos/dados'
os.makedirs(PASTA_SAIDA, exist_ok=True)

def gerar_dados_simulados(n_samples=1000):
    """Gera dados de vendas fictícios e salva em um arquivo CSV."""
    random.seed(42)
    data_inicial = datetime(2024, 1, 1)
    
    datas = [(data_inicial + timedelta(days=random.randint(0, 180))).strftime('%Y-%m-%d') for _ in range(n_samples)]
    produtos = ['Eletrônicos', 'Roupas', 'Alimentos', 'Casa', 'Esportes']
    categorias = [random.choice(produtos) for _ in range(n_samples)]
    valores = [round(random.expovariate(1/200), 2) for _ in range(n_samples)]
    quantidades = [random.randint(1, 10) for _ in range(n_samples)]
    totais = [round(v * q, 2) for v, q in zip(valores, quantidades)]
    
    csv_path = os.path.join(PASTA_SAIDA, 'dados_vendas.csv')
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Data', 'Produto', 'Valor', 'Quantidade', 'Total'])
        for i in range(n_samples):
            writer.writerow([datas[i], categorias[i], valores[i], quantidades[i], totais[i]])
            
    return datas, categorias, totais

def processar_analises(datas, categorias, totais):
    """Processa e agrupa as métricas necessárias para os gráficos."""
    vendas_por_categoria = defaultdict(float)
    vendas_mensal = defaultdict(float)
    
    for cat, total in zip(categorias, totais):
        vendas_por_categoria[cat] += total
        
    for data, total in zip(datas, totais):
        mes = data[:7]  # YYYY-MM
        vendas_mensal[mes] += total
        
    return vendas_por_categoria, vendas_mensal

def salvar_grafico_categorias(vendas_por_categoria):
    """Gera o gráfico de barras e adiciona a porcentagem em cada barra."""
    # Ordena as categorias por valor de faturamento (maior para menor)
    categorias_ordenadas = sorted(vendas_por_categoria.items(), key=lambda x: x[1], reverse=True)
    cats, valores = zip(*categorias_ordenadas)
    
    total_geral = sum(valores)
    
    plt.figure()
    ax = sns.barplot(x=list(valores), y=list(cats), palette='viridis')
    
    # Adiciona os rótulos de porcentagem e valor bruto no final de cada barra
    for i, barra in enumerate(ax.patches):
        valor = valores[i]
        porcentagem = (valor / total_geral) * 100
        # Texto formatado: R$ Valor (00.0%)
        texto = f' R$ {valor:,.2f} ({porcentagem:.1f}%)'
        
        # Posiciona o texto exatamente ao lado direito da barra correspondente
        ax.text(valor, barra.get_y() + barra.get_height()/2, texto, 
                va='center', ha='left', fontsize=11, fontweight='bold')
                
    plt.title('Faturamento Total e Representatividade por Categoria', pad=15, fontsize=14, fontweight='bold')
    plt.xlabel('Faturamento (R$)')
    plt.ylabel('Categoria')
    
    # Aumenta o limite do eixo X para o texto não ficar cortado na imagem
    ax.set_xlim(0, max(valores) * 1.25)
    plt.tight_layout()
    
    path_salvamento = os.path.join(PASTA_SAIDA, 'vendas_por_categoria.jpg')
    plt.savefig(path_salvamento, format='jpg', dpi=300)
    plt.close()

def salvar_grafico_tendencia(vendas_mensal):
    """Gera e salva o gráfico de linha da tendência temporal em JPG."""
    meses_ordenados = sorted(vendas_mensal.items())
    meses, valores = zip(*meses_ordenados)
    
    plt.figure()
    sns.lineplot(x=list(meses), y=list(valores), marker='o', color='#1f77b4', linewidth=2.5)
    plt.title('Tendência Temporal de Vendas (Mensal)', pad=15, fontsize=14, fontweight='bold')
    plt.xlabel('Mês')
    plt.ylabel('Faturamento Total (R$)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    path_salvamento = os.path.join(PASTA_SAIDA, 'tendencia_vendas_mensal.jpg')
    plt.savefig(path_salvamento, format='jpg', dpi=300)
    plt.close()

def main():
    print("=" * 60)
    print("INICIANDO GERACÃO E ANÁLISE DE DADOS")
    print("=" * 60)
    
    datas, categorias, totais = gerar_dados_simulados()
    vendas_cat, vendas_mes = processar_analises(datas, categorias, totais)
    
    print("\n[1/2] Criando gráfico de categorias com porcentagens...")
    salvar_grafico_categorias(vendas_cat)
    
    print("[2/2] Criando gráfico de tendência temporal...")
    salvar_grafico_tendencia(vendas_mes)
    
    print("\n" + "=" * 60)
    print("ARQUIVOS SALVOS EM:", PASTA_SAIDA)
    print("-" * 60)
    print("✅ dados_vendas.csv - Base de dados bruta")
    print("✅ vendas_por_categoria.jpg - Gráfico de barras com %")
    print("✅ tendencia_vendas_mensal.jpg - Gráfico de linha temporal")
    print("=" * 60)
    print("\n🚀 Script executado com sucesso!")

if __name__ == "__main__":
    main()
