from numpy import rint
import pandas as pd

def carregar_dados(caminho_arquivo):
    try:
        return pd.read_csv(caminho_arquivo, sep=",")
    except FileNotFoundError:
        print("Arquivo não encontrado. Verifique o caminho e tente novamente.")
        return None

def validar_dados(df):
    df["preço"] = pd.to_numeric(df["preço"], errors='coerce')
    return df.dropna()

def calcular_metricas(df):
    total_vendas = df["preço"].sum()
    media_vendas = df["preço"].mean()
    maior_venda = df["preço"].max()
    menor_venda = df["preço"].min()
    return total_vendas, media_vendas, maior_venda, menor_venda

def vendas_por_categoria(df):
    return df.groupby("categoria")["preço"].sum()

def main():
    print("Iniciando análise de vendas...")
    caminho_arquivo = "vendas.csv"
    df = carregar_dados(caminho_arquivo)
    if df is None:
        print("Erro ao carregar os dados.")
        return
    df = validar_dados(df)

    print("Dados carregados com sucesso.")

    total_vendas, media_vendas, maior_venda, menor_venda = calcular_metricas(df)
    resumo_categoria = vendas_por_categoria(df)

    print("=== Análise de Vendas ===")
    print(f"Total de Vendas: R$ {total_vendas:.2f}")
    print(f"Média de Vendas: R$ {media_vendas:.2f}")
    print(f"Maior Venda: R$ {maior_venda:.2f}")
    print(f"Menor Venda: R$ {menor_venda:.2f}")

    print("\nvendas por categoria:")
    print(resumo_categoria)

    print(f"\nTotal de registros analisados: {len(df)}")

if __name__ == "__main__":
        main()