# 🏗️ Arquitetura Técnica

Documentação técnica completa da aplicação AI Survey Generator.

---

## 📦 Stack Tecnológico

### Backend/Framework
- **Streamlit 1.32.0** — Framework web interativo em Python
- **Python 3.11+** — Linguagem de programação

### IA & NLP
- **Google Generative AI (Gemini 1.5 Flash)** — Geração de inquéritos e análise de respostas
- **API Rate Limit:** 60 requisições/minuto (gratuito)

### Dados & Análise
- **Pandas 2.1.3** — Manipulação de DataFrames
- **Matplotlib 3.8.2** — Visualizações de gráficos
- **Session State** — Armazenamento em memória

### Geração de Documentos
- **fpdf2 2.7.0** — Criação de PDFs em memória (sem ficheiros no disco)

### Deployment
- **Streamlit Community Cloud** — Hosting gratuito
- **GitHub** — Versionamento e CI/CD
- **Secrets Manager** — Gestão de API Keys

---

## 🏛️ Arquitetura do Sistema

```
┌─────────────────────────────────────────────────────────┐
│                    Streamlit UI (app.py)               │
│                                                         │
│  ┌─────────────────────────────────────────────────┐  │
│  │  SIDEBAR: API Key Configuration                │  │
│  └─────────────────────────────────────────────────┘  │
│                                                         │
│  ┌─────────────────┐  ┌──────────────────────────┐   │
│  │  LEFT COLUMN    │  │  RIGHT COLUMN            │   │
│  │                 │  │                          │   │
│  │  Input Objetivo │  │  Dashboard Analítico     │   │
│  │  Gerar Survey   │  │  Gráficos Matplotlib     │   │
│  │  Form Render    │  │  Análise IA              │   │
│  │  Simular Dados  │  │  PDF Download            │   │
│  └─────────────────┘  └──────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
           ▼                      ▼
┌──────────────────────────────────────────────────────┐
│            Serviços de Lógica (services/)             │
│                                                       │
│  ┌────────────────────┐  ┌────────────────────────┐ │
│  │ gemini_service.py  │  │ survey_service.py      │ │
│  │                    │  │                        │ │
│  │ • generate_survey()│  │ • generate_simulated() │ │
│  │ • generate_report()│  │ • generate_dataset()   │ │
│  └────────────────────┘  │ • validate_survey()    │ │
│                          └────────────────────────┘ │
│                                                       │
│  ┌────────────────────────────────────────────────┐ │
│  │ analysis_service.py                             │ │
│  │                                                 │ │
│  │ • responses_to_dataframe()                     │ │
│  │ • get_scale_statistics()                       │ │
│  │ • get_choice_frequency()                       │ │
│  └────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────┘
           ▼                      ▼
┌──────────────────────────────────────────────────────┐
│            Utilitários (utils/)                       │
│                                                       │
│  ┌──────────────────┐  ┌────────────────────────┐  │
│  │ json_utils.py    │  │ pdf_generator.py       │  │
│  │                  │  │                        │  │
│  │ • clean_json()   │  │ • generate_report_pdf()│  │
│  │ • validate()     │  │ • get_pdf_bytes()      │  │
│  │ • sanitize()     │  └────────────────────────┘  │
│  └──────────────────┘                               │
│                                                       │
│  ┌────────────────────────────────────────────────┐ │
│  │ chart_generator.py                             │ │
│  │                                                 │ │
│  │ • create_scale_distribution()                  │ │
│  │ • create_choice_distribution()                 │ │
│  │ • create_yes_no_distribution()                 │ │
│  │ • create_response_rate_chart()                 │ │
│  └────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────┘
           ▼                      ▼
┌──────────────────────────────────────────────────────┐
│            Serviços Externos                          │
│                                                       │
│  • Google Generative AI (Gemini 1.5 Flash)          │
│  • Streamlit Community Cloud (Hosting)              │
└──────────────────────────────────────────────────────┘
```

---

## 🔄 Fluxo de Dados

### 1. Geração de Inquérito

```
Utilizador digita objetivo
    ▼
GeminiService.generate_survey(objetivo)
    ▼
Gemini API retorna JSON
    ▼
JSONUtils.clean_json_response(json_bruto)
    ▼
JSONUtils.validate_survey_structure()
    ▼
st.session_state["survey_data"] = inquérito
    ▼
Renderização do formulário
```

### 2. Simulação de Respostas

```
SurveyService.generate_dataset(survey_data, num=50)
    ▼
Para cada resposta:
  - Gera valores aleatórios por tipo de pergunta
  - Guarda em lista
    ▼
st.session_state["survey_dataset"] = [resposta1, resposta2, ...]
    ▼
Converte para DataFrame (Pandas)
```

### 3. Análise de Dados

```
responses_df = AnalysisService.responses_to_dataframe()
    ▼
Para cada pergunta:
  - Se escala: calcula média, mediana, desvio padrão
  - Se múltipla escolha: conta frequências
  - Se texto: mostra amostras
    ▼
ChartGenerator cria gráficos matplotlib
    ▼
st.image() exibe no dashboard
```

### 4. Geração de Relatório IA

```
GeminiService.generate_report(survey, responses_df)
    ▼
Envia para Gemini:
  - Perguntas do inquérito
  - Amostra de respostas
  - Estatísticas
    ▼
Gemini retorna texto de análise
    ▼
JSONUtils.sanitize_text() prepara para PDF
    ▼
st.session_state["report_text"] = relatório
```

### 5. Export PDF

```
PDFGenerator.generate_report_pdf(survey, stats, report)
    ▼
FPDF cria documento em memória (BytesIO)
    ▼
Adiciona: cabeçalho, estatísticas, relatório
    ▼
st.download_button() oferece download
```

---

## 📊 Estrutura de Dados

### Survey Data (JSON)

```json
{
  "titulo": "Avaliação de Satisfação",
  "descricao": "Pesquisa de satisfação de clientes",
  "perguntas": [
    {
      "id": 1,
      "tipo": "texto",
      "pergunta": "Qual é seu feedback?"
    },
    {
      "id": 2,
      "tipo": "escala",
      "pergunta": "Como nos avalia?",
      "min": 1,
      "max": 5
    },
    {
      "id": 3,
      "tipo": "sim_nao",
      "pergunta": "Recomendaria?"
    },
    {
      "id": 4,
      "tipo": "multipla_escolha",
      "pergunta": "Qual categoria?",
      "opcoes": ["A", "B", "C"]
    }
  ]
}
```

### Respostas (DataFrame)

```
   1                 2  3     4
0  "Muito bom"       4  Sim   A
1  "Excelente"       5  Sim   B
2  "Aceitável"       3  Não   A
3  "Precisa melhorar" 2  Não   C
```

### Session State

```python
st.session_state = {
    "api_key": "sua_chave_gemini",
    "survey_data": {...},           # dict com estrutura do inquérito
    "survey_dataset": [...],        # list de dicts com respostas
    "answers": {...},               # dict com respostas do utilizador
    "report_text": "..."            # string com relatório
}
```

---

## 🔐 Segurança

### API Key Management

1. **Input Priority:**
   - st.text_input() (utilizador digita)
   - st.secrets (Streamlit Cloud)
   - os.getenv() (variável ambiente)

2. **Nunca:**
   - Armazenar em código
   - Comitar em Git
   - Exibir em logs

3. **Sempre:**
   - Usar `type="password"` em inputs
   - Guardar em st.secrets
   - Validar antes de usar

### Sanitização de Dados

```python
# Para PDF (latin-1 compatível)
text.encode("latin-1", "ignore").decode("latin-1")

# Para JSON
json.loads(response)  # Valida estrutura
```

---

## 🧪 Testes Recomendados

### Teste Local (pytest)

```bash
pip install pytest
pytest tests/
```

### Teste de Stress

```python
# Gerar 1000 respostas
dataset = SurveyService.generate_dataset(survey, num_responses=1000)

# Medir tempo
import time
start = time.time()
# ... processar ...
print(f"Tempo: {time.time() - start}s")
```

### Teste de API

```python
# Sem API Key
try:
    gemini = GeminiService("")
    gemini.generate_survey("test")
except Exception as e:
    print(f"✅ Erro esperado: {e}")
```

---

## 📈 Performance

### Tempos Esperados

| Operação | Tempo |
|----------|-------|
| Gerar inquérito (Gemini) | 3-5s |
| Gerar 50 respostas | <1s |
| Criar gráficos | <2s |
| Gerar relatório (Gemini) | 5-10s |
| Gerar PDF | <1s |

### Limitações

- **Streamlit Cloud:** 1GB RAM gratuito
- **Gemini:** 60 req/min (gratuito)
- **Streamlit:** Recarrega página inteira em cada input
- **PDF:** Max 200+ páginas antes de lentidão

### Otimizações

```python
# Cache de funções pesadas
@st.cache_data(ttl=3600)
def expensive_function():
    return result

# Lazy loading de gráficos
if st.session_state["show_charts"]:
    chart = generate_chart()
```

---

## 🚀 Deploy Architecture

```
GitHub Repository
    ↓
Streamlit Cloud detects push
    ↓
Instala requirements.txt
    ↓
Executa app.py
    ↓
Carrega secrets (API Key)
    ↓
Aplicação roda em https://username-appname.streamlit.app
```

---

## 🔧 Extensibilidade

### Adicionar novo tipo de pergunta

1. Edite `gemini_service.py` — prompt para incluir tipo
2. Edite `survey_service.py` — gerador de simulação
3. Edite `app.py` — renderização na UI
4. Edite `chart_generator.py` — visualização

### Conectar a base de dados

```python
# Adicione em services/database_service.py
import sqlite3  # ou supabase, firebase, etc

def save_survey(survey_data):
    # Guardar no banco
    pass
```

### Integrar com email

```python
# Adicione em utils/email_utils.py
import smtplib

def send_report_email(email, pdf_bytes):
    # Enviar PDF por email
    pass
```

---

## 📚 Referências

- [Streamlit Docs](https://docs.streamlit.io)
- [Gemini API](https://ai.google.dev/docs)
- [Pandas Docs](https://pandas.pydata.org/docs)
- [Matplotlib Docs](https://matplotlib.org/docs)
- [fpdf2 Docs](https://py-pdf.github.io/fpdf2)

---

## 🎓 Padrões de Código

### Type Hints

```python
def function(param: str, items: List[Dict[str, Any]]) -> Dict[str, float]:
    """Docstring"""
    pass
```

### Docstrings

```python
def method(self, arg: str) -> bool:
    """
    Descrição breve.
    
    Args:
        arg (str): Descrição do argumento
        
    Returns:
        bool: Descrição do retorno
        
    Raises:
        ValueError: Se algo der errado
    """
```

### Tratamento de Erros

```python
try:
    result = gemini.generate_survey(objective)
except Exception as e:
    st.error(f"❌ Erro: {str(e)}")
    return None
```

---

## 📞 Suporte Técnico

Para questões técnicas:

1. **Streamlit:** `st.help()` ou [Streamlit Docs](https://docs.streamlit.io)
2. **Gemini:** [API Console](https://aistudio.google.com)
3. **Código:** Verifique docstrings nos ficheiros
4. **Debug:** Ative logs em Settings > View logs

---

**Desenvolvido com ❤️ para demonstrações comerciais de IA.**
