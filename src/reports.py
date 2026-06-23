import pandas as pd
import plotly.express as px
import json
from pathlib import Path

def salvar_dados_consolidados(resultados: list, output_path: Path):
    """Salva o documento JSON com todos os resultados processados."""
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(resultados, f, indent=2, ensure_ascii=False)

def gerar_dashboard_html(resultados: list, output_path: Path):
    """Cria um documento HTML contendo gráficos dinâmicos das análises."""
    df = pd.DataFrame(resultados)
    
    fig_cat = px.histogram(df, x="categoria", title="Distribuição por Categoria", color="categoria")
    fig_urg = px.histogram(df, x="urgencia", title="Nível de Urgência Operacional", color="urgencia", 
                           category_orders={"urgencia": ["Baixa", "Média", "Alta", "Crítica"]})
    fig_prod = px.pie(df, names="produto", title="Produtos Bancários Mais Reclamados")
    
    div_cat = fig_cat.to_html(full_html=False, include_plotlyjs='cdn')
    div_urg = fig_urg.to_html(full_html=False, include_plotlyjs='cdn')
    div_prod = fig_prod.to_html(full_html=False, include_plotlyjs='cdn')
    
    html_content = f"""
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>FinGuard - Dashboard de Análise</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 30px; background-color: #f4f6f9; }}
            h1 {{ color: #1e293b; text-align: center; }}
            .container {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; }}
            .card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); width: 45%; min-width: 400px; }}
            .full-card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); width: 93%; margin-top: 20px; }}
        </style>
    </head>
    <body>
        <h1>📊 FinGuard - Resultados das Análises de Reclamações</h1>
        <hr>
        <div class="container">
            <div class="card">{div_cat}</div>
            <div class="card">{div_prod}</div>
            <div class="full-card">{div_urg}</div>
        </div>
    </body>
    </html>
    """
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)