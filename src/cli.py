import typer
import pandas as pd
import json
from pathlib import Path
from src.analyzer import inicializar_bedrock_agent, classificar_com_agente_console
from src.reports import salvar_dados_consolidados, gerar_dashboard_html

app = typer.Typer(help="FinGuard CLI - Classificador Inteligente de Ouvidoria")

@app.command()
def texto_avulso(
    texto: str = typer.Argument(..., help="Texto livre da reclamação para analisar em tempo real.")
):
    """Analisa uma única reclamação direto no terminal (Excelente para o Live Demo)."""
    typer.echo("🤖 Conectando ao Amazon Bedrock...")
    client = inicializar_bedrock_agent()
    
    resultado = classificar_com_agente_console(client, texto)
    
    typer.secho("\n✅ Análise Concluída:", fg=typer.colors.GREEN, bold=True)
    typer.echo(json.dumps(resultado, indent=2, ensure_ascii=False))

@app.command()
def processar_lote(
    csv_path: Path = typer.Option(..., "--input", "-i", help="Caminho do arquivo CSV do dataset."),
    output_dir: Path = typer.Option(Path("./output"), "--output", "-o", help="Diretório para salvar as saídas.")
):
    """Processa o lote completo de 500 reclamações e gera os relatórios exigidos."""
    if not csv_path.exists():
        typer.secho(f"❌ Erro: Arquivo {csv_path} não encontrado.", fg=typer.colors.RED, bold=True)
        raise typer.Exit(code=1)
        
    typer.echo(f"📂 Carregando dataset: {csv_path}...")
    df = pd.read_csv(csv_path)
    
    if "texto_reclamacao" not in df.columns:
        typer.secho("❌ Erro: O CSV deve conter a coluna 'texto_reclamacao'.", fg=typer.colors.RED, bold=True)
        raise typer.Exit(code=1)
        
    client = inicializar_bedrock_agent()
    resultados_totais = []
    
    typer.echo(f"🚀 Iniciando processamento de {len(df)} linhas via LLM...")
    
    with typer.progressbar(df.iterrows(), length=len(df), label="Analisando") as barra:
        for idx, linha in barra:
            texto_original = str(linha["texto_reclamacao"])
            
            analise = classificar_com_agente_console(client, texto_original)
            
            analise["id"] = linha.get("id", f"REC-GEN-{idx}")
            resultados_totais.append(analise)
            
    output_dir.mkdir(parents=True, exist_ok=True)
    
    json_out = output_dir / "resultados.json"
    html_out = output_dir / "documento.html"
    
    salvar_dados_consolidados(resultados_totais, json_out)
    gerar_dashboard_html(resultados_totais, html_out)
    
    typer.secho(f"\n🎉 Processamento Concluído com Sucesso!", fg=typer.colors.GREEN, bold=True)
    typer.echo(f"💾 Dados salvos em: {json_out}")
    typer.echo(f"📈 Dashboard gerado em: {html_out}")

if __name__ == "__main__":
    app()