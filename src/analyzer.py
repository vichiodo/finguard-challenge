import boto3
import json
import uuid

def inicializar_bedrock_agent():
    return boto3.client(service_name="bedrock-agent-runtime", region_name="us-east-1")

def classificar_com_agente_console(client, texto_reclamacao: str) -> dict:
    AGENT_ID = "GHGGIGEDY5"
    AGENT_ALIAS_ID = "NZMAJTLX4X"
    
    session_id = str(uuid.uuid4())
    
    try:
        response = client.invoke_agent(
            agentId=AGENT_ID,
            agentAliasId=AGENT_ALIAS_ID,
            sessionId=session_id,
            inputText=texto_reclamacao
        )
        
        resposta_completa = ""
        for event in response.get("completion"):
            chunk = event.get("chunk")
            if chunk:
                resposta_completa += chunk.get("bytes").decode("utf-8")
        
        resposta_limpa = resposta_completa.replace("```json", "").replace("```", "").strip()
        
        return json.loads(resposta_limpa)
        
    except Exception as e:
        print(f"Erro ao invocar o Agente do Bedrock: {e}")
        return {
            "categoria": "Outros",
            "produto": "Não Identificado",
            "sentimento": "Neutro",
            "urgencia": "Baixa",
            "resumo": f"Falha na comunicação com o agente: {str(e)}"
        }