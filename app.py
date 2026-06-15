"""
AI Survey Generator + AI Reports
Aplicação Streamlit para geração automática de inquéritos com IA
Deploy: Streamlit Community Cloud
"""

import streamlit as st
import os
import pandas as pd
from io import BytesIO

# Imports dos serviços
from services.gemini_service import GeminiService
from services.survey_service import SurveyService
from services.analysis_service import AnalysisService
from utils.json_utils import JSONUtils
from utils.pdf_generator import PDFGenerator
from utils.chart_generator import ChartGenerator


# ═══════════════════════════════════════════════════════════════
#  CONFIGURAÇÃO PÁGINA
# ═══════════════════════════════════════════════════════════════

st.set_page_config(
    page_title="AI Survey Generator",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📋 AI Survey Generator + AI Reports")
st.markdown("*Crie inquéritos inteligentes com IA | Analise respostas | Gere relatórios profissionais*")


# ═══════════════════════════════════════════════════════════════
#  SIDEBAR — CONFIGURAÇÃO API
# ═══════════════════════════════════════════════════════════════

with st.sidebar:
    st.header("⚙️ Configuração")
    
    # Campo de API Key
    api_key_input = st.text_input(
        "🔑 Gemini API Key",
        type="password",
        placeholder="Deixe vazio para usar st.secrets"
    )
    
    # Prioridade: input > secrets > env
    if api_key_input:
        api_key = api_key_input
    elif "GEMINI_API_KEY" in st.secrets:
        api_key = st.secrets["GEMINI_API_KEY"]
    else:
        api_key = os.getenv("GEMINI_API_KEY")
    
    st.session_state["api_key"] = api_key
    
    if not api_key:
        st.warning("⚠️ Configure a Gemini API Key para continuar")
    else:
        st.success("✅ API Key configurada")
    
    st.divider()
    st.info("💡 Dica: Configure seu secrets em Settings > Secrets")


# ═══════════════════════════════════════════════════════════════
#  INICIALIZAÇÃO SESSION STATE
# ═══════════════════════════════════════════════════════════════

if "survey_data" not in st.session_state:
    st.session_state["survey_data"] = None

if "answers" not in st.session_state:
    st.session_state["answers"] = {}

if "survey_dataset" not in st.session_state:
    st.session_state["survey_dataset"] = None

if "report_text" not in st.session_state:
    st.session_state["report_text"] = None


# ═══════════════════════════════════════════════════════════════
#  LAYOUT PRINCIPAL (2 COLUNAS)
# ═══════════════════════════════════════════════════════════════

left_col, right_col = st.columns([1, 1], gap="medium")

# ═══════════════════════════════════════════════════════════════
#  COLUNA ESQUERDA — CRIAÇÃO DE INQUÉRITO
# ═══════════════════════════════════════════════════════════════

with left_col:
    st.subheader("📝 Criar Inquérito")
    
    objective = st.text_area(
        "Descreva o objetivo do seu inquérito:",
        placeholder="Ex: Avaliação da satisfação dos clientes com nosso serviço",
        height=80
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        generate_btn = st.button("🔮 Gerar Inquérito", use_container_width=True)
    
    with col2:
        st.button("🆚 Exemplo", use_container_width=True)
    
    # Processamento: Gerar Inquérito
    if generate_btn:
        if not st.session_state["api_key"]:
            st.error("❌ API Key não configurada")
        elif not objective.strip():
            st.warning("⚠️ Descreva o objetivo do inquérito")
        else:
            with st.spinner("🤖 Gerando inquérito com Gemini..."):
                try:
                    gemini = GeminiService(st.session_state["api_key"])
                    response = gemini.generate_survey(objective)
                    
                    # Limpar JSON
                    survey_data = JSONUtils.clean_json_response(response)
                    
                    # Validar estrutura
                    if JSONUtils.validate_survey_structure(survey_data):
                        st.session_state["survey_data"] = survey_data
                        st.session_state["survey_dataset"] = None
                        st.session_state["answers"] = {}
                        st.success("✅ Inquérito gerado com sucesso!")
                    else:
                        st.error("❌ Estrutura de inquérito inválida")
                
                except Exception as e:
                    st.error(f"❌ Erro ao gerar inquérito: {str(e)}")
    
    # Renderizar Formulário
    if st.session_state["survey_data"]:
        st.divider()
        st.subheader("📋 Formulário de Resposta")
        
        survey = st.session_state["survey_data"]
        st.write(f"**{survey['titulo']}**")
        st.caption(survey.get('descricao', ''))
        
        # Renderizar cada pergunta
        for pergunta in survey.get("perguntas", []):
            q_id = str(pergunta["id"])
            q_label = pergunta["pergunta"]
            q_type = pergunta["tipo"]
            
            if q_type == "texto":
                st.session_state["answers"][q_id] = st.text_area(
                    q_label,
                    value=st.session_state["answers"].get(q_id, ""),
                    key=f"q_{q_id}"
                )
            
            elif q_type == "escala":
                min_val = pergunta.get("min", 1)
                max_val = pergunta.get("max", 5)
                st.session_state["answers"][q_id] = st.slider(
                    q_label,
                    min_value=min_val,
                    max_value=max_val,
                    value=st.session_state["answers"].get(q_id, min_val),
                    key=f"q_{q_id}"
                )
            
            elif q_type == "sim_nao":
                st.session_state["answers"][q_id] = st.radio(
                    q_label,
                    options=["Sim", "Não"],
                    index=0 if st.session_state["answers"].get(q_id) == "Sim" else 1,
                    key=f"q_{q_id}"
                )
            
            elif q_type == "multipla_escolha":
                opcoes = pergunta.get("opcoes", [])
                selected = st.session_state["answers"].get(q_id)
                index = opcoes.index(selected) if selected in opcoes else 0
                st.session_state["answers"][q_id] = st.selectbox(
                    q_label,
                    options=opcoes,
                    index=index,
                    key=f"q_{q_id}"
                )
        
        # Botões de simulação
        st.divider()
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("⚡ Simular Respostas", use_container_width=True):
                simulated = SurveyService.generate_simulated_answers(survey)
                st.session_state["answers"] = simulated
                st.success("✅ Respostas simuladas!")
                st.rerun()
        
        with col2:
            if st.button("🚀 Gerar 50 Respostas", use_container_width=True):
                with st.spinner("Gerando dataset simulado..."):
                    dataset = SurveyService.generate_dataset(survey, num_responses=50)
                    st.session_state["survey_dataset"] = dataset
                    st.success("✅ 50 respostas geradas!")


# ═══════════════════════════════════════════════════════════════
#  COLUNA DIREITA — ANÁLISE E RELATÓRIO
# ═══════════════════════════════════════════════════════════════

with right_col:
    st.subheader("📊 Dashboard Analítico")
    
    # Verificar se há dados para análise
    if st.session_state["survey_dataset"]:
        responses_df = AnalysisService.responses_to_dataframe(
            st.session_state["survey_dataset"]
        )
        
        # Sumário geral
        summary = AnalysisService.get_survey_summary(
            responses_df,
            st.session_state["survey_data"]
        )
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total de Respostas", summary["total_respostas"])
        with col2:
            st.metric("Total de Perguntas", summary["total_perguntas"])
        with col3:
            st.metric("Taxa Média", f"{summary['taxa_resposta_media']:.1f}%")
        
        st.divider()
        
        # Gráficos por tipo de pergunta
        st.write("**Distribuições por Pergunta:**")
        
        survey = st.session_state["survey_data"]
        
        for pergunta in survey.get("perguntas", []):
            q_id = str(pergunta["id"])
            q_type = pergunta["tipo"]
            q_label = pergunta["pergunta"]
            
            col_chart, col_stats = st.columns([2, 1])
            
            with col_chart:
                if q_type == "escala":
                    chart = ChartGenerator.create_scale_distribution(
                        responses_df, q_id, q_label
                    )
                    if chart:
                        st.image(chart, use_column_width=True)
                
                elif q_type in ["multipla_escolha", "sim_nao"]:
                    if q_type == "sim_nao":
                        chart = ChartGenerator.create_yes_no_distribution(
                            responses_df, q_id, q_label
                        )
                    else:
                        chart = ChartGenerator.create_choice_distribution(
                            responses_df, q_id, q_label
                        )
                    if chart:
                        st.image(chart, use_column_width=True)
            
            with col_stats:
                st.caption(f"**Pergunta {pergunta['id']}**")
                if q_type == "escala":
                    stats = AnalysisService.get_scale_statistics(responses_df, q_id)
                    st.write(f"Média: {stats.get('media', 'N/A'):.2f}")
                    st.write(f"Mediana: {stats.get('mediana', 'N/A'):.0f}")
                else:
                    freq = AnalysisService.get_choice_frequency(responses_df, q_id)
                    for option, count in list(freq.items())[:3]:
                        st.write(f"{option}: {count}")
        
        st.divider()
        
        # Botão para gerar relatório IA
        if st.button("🤖 Gerar Relatório Executivo", use_container_width=True):
            if not st.session_state["api_key"]:
                st.error("❌ API Key não configurada")
            else:
                with st.spinner("📝 Gerando relatório com IA..."):
                    try:
                        gemini = GeminiService(st.session_state["api_key"])
                        report = gemini.generate_report(
                            st.session_state["survey_data"],
                            responses_df
                        )
                        st.session_state["report_text"] = report
                        st.success("✅ Relatório gerado!")
                    except Exception as e:
                        st.error(f"❌ Erro ao gerar relatório: {str(e)}")
        
        # Exibir relatório
        if st.session_state["report_text"]:
            st.divider()
            st.subheader("📄 Relatório Executivo")
            st.write(st.session_state["report_text"])
            
            # Botão de download PDF
            pdf_generator = PDFGenerator()
            pdf_file = pdf_generator.generate_report_pdf(
                st.session_state["survey_data"],
                summary,
                st.session_state["report_text"]
            )
            
            st.download_button(
                label="📥 Descarregar Relatório (PDF)",
                data=pdf_file.getvalue(),
                file_name="relatorio_executivo.pdf",
                mime="application/pdf",
                use_container_width=True
            )
    
    else:
        st.info("💡 Gere um inquérito e 50 respostas para ver análises aqui")


# ═══════════════════════════════════════════════════════════════
#  RODAPÉ
# ═══════════════════════════════════════════════════════════════

st.divider()
col1, col2, col3 = st.columns(3)

with col1:
    st.caption("🚀 Powered by Streamlit")
with col2:
    st.caption("🤖 Gemini 1.5 Flash")
with col3:
    st.caption("📊 AI Survey Generator v1.0")
