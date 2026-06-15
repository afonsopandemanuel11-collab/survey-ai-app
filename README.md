# 📋 AI Survey Generator + AI Reports

Uma aplicação Streamlit **completa e profissional** para gerar inquéritos automaticamente com IA, simular respostas, analisar dados e exportar relatórios em PDF.

**Pronta para deploy no Streamlit Community Cloud — sem configuração adicional necessária.**

---

## 🎯 Funcionalidades

✅ **Geração Automática de Inquéritos** com Gemini AI  
✅ **Renderização Dinâmica** de formulários (texto, escala, sim/não, múltipla escolha)  
✅ **Simulação de Respostas** individuais e em massa (50+ respostas)  
✅ **Dashboard Analítico** com gráficos automáticos  
✅ **Análise com IA** para gerar relatórios executivos  
✅ **Exportação em PDF** profissional  
✅ **Interface Intuitiva** e pronta para demonstrações comerciais  

---

## 🚀 Quick Start (Desenvolvimento Local)

### 1. Clone ou copie o projeto

```bash
cd survey-ai-app
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure sua API Key

Opção A: Variável de ambiente
```bash
export GEMINI_API_KEY="sua_chave_aqui"
```

Opção B: Streamlit Secrets (recomendado)
```bash
mkdir -p ~/.streamlit
echo 'GEMINI_API_KEY = "sua_chave_aqui"' >> ~/.streamlit/secrets.toml
```

### 5. Execute localmente

```bash
streamlit run app.py
```

A aplicação abrirá em `http://localhost:8501`

---

## 🌐 Deploy no Streamlit Community Cloud

### Passo 1: Prepare o repositório GitHub

```bash
git init
git add .
git commit -m "Initial commit: AI Survey Generator"
git remote add origin https://github.com/seu_usuario/survey-ai-app.git
git branch -M main
git push -u origin main
```

### Passo 2: Conecte ao Streamlit Community Cloud

1. Aceda a [https://streamlit.io/cloud](https://streamlit.io/cloud)
2. Clique em **"New app"**
3. Selecione seu repositório GitHub
4. **Branch:** main
5. **Main file path:** app.py
6. Clique em **"Deploy"**

### Passo 3: Configure Secrets

Após o deploy:

1. Aceda à aba **Settings** (engrenagem ⚙️)
2. Clique em **Secrets**
3. Adicione sua API Key:

```toml
GEMINI_API_KEY = "sua_chave_do_gemini_aqui"
```

4. Salve e a aplicação recarregará automaticamente

---

## 📋 Estrutura do Projeto

```
survey-ai-app/
├── app.py                          # Aplicação principal
├── requirements.txt                # Dependências Python
├── README.md                       # Este ficheiro
│
├── services/
│   ├── gemini_service.py          # Integração com Gemini API
│   ├── survey_service.py          # Lógica de inquéritos
│   └── analysis_service.py        # Análise estatística
│
└── utils/
    ├── json_utils.py              # Limpeza e validação JSON
    ├── pdf_generator.py           # Geração de PDFs
    └── chart_generator.py         # Gráficos matplotlib
```

---

## 🎓 Como Usar

### 1. **Criar um Inquérito**

- Insira uma descrição do objetivo (ex: "Avaliação de satisfação de clientes")
- Clique em **"🔮 Gerar Inquérito"**
- A IA gerará automaticamente um inquérito com 5-15 perguntas

### 2. **Preencher o Formulário**

- Responda manualmente às perguntas
- Ou clique em **"⚡ Simular Respostas"** para preenchimento automático

### 3. **Gerar Dados para Análise**

- Clique em **"🚀 Gerar 50 Respostas"** para criar um dataset simulado
- Ideal para demonstrações sem participantes reais

### 4. **Analisar Resultados**

- Dashboard aparece automaticamente com:
  - Métricas resumidas
  - Gráficos de distribuição
  - Estatísticas por pergunta

### 5. **Gerar Relatório**

- Clique em **"🤖 Gerar Relatório Executivo"**
- A IA analisa os dados e cria um relatório profissional

### 6. **Exportar PDF**

- Clique em **"📥 Descarregar Relatório (PDF)"**
- Ficheiro pronto para apresentações

---

## 🔑 Obter Gemini API Key

1. Aceda a [https://aistudio.google.com](https://aistudio.google.com)
2. Clique em **"Get API Key"** (canto superior direito)
3. Clique em **"Create API Key"**
4. Copie a chave gerada

⚠️ **NUNCA partilhe sua chave publicamente**

---

## 💡 Exemplos de Objetivos

- "Avaliação da satisfação dos clientes com nosso serviço"
- "Pesquisa de mercado para novo produto de tecnologia"
- "Análise de desempenho de colaboradores"
- "Avaliação de qualidade de formação interna"
- "Estudo sobre preferências de consumidores"
- "Pesquisa de satisfação de utilizadores"

---

## ⚙️ Configuração Avançada

### Session State

A aplicação utiliza `st.session_state` para manter dados entre recarregamentos:

```python
st.session_state["survey_data"]      # Inquérito gerado
st.session_state["survey_dataset"]   # Respostas simuladas
st.session_state["answers"]          # Respostas do utilizador
st.session_state["report_text"]      # Relatório gerado
st.session_state["api_key"]          # API Key
```

### Limpeza de JSON

A função `clean_json_response()` trata:
- Blocos markdown ```json
- Espaços inválidos
- Caracteres especiais
- Validação de estrutura

---

## 🛠️ Troubleshooting

### Erro: "API Key não configurada"

**Solução:** Configure em Settings > Secrets no Streamlit Community Cloud

### Erro: "JSON inválido"

**Solução:** O Gemini às vezes retorna markdown. Atualize `gemini_service.py` para:

```python
# Adicione ao início do prompt
"Responda APENAS com JSON válido, sem markdown ou blocos de código."
```

### Gráficos não aparecem

**Solução:** Reinicie a aplicação com `Ctrl+R`

### PDF com caracteres estranhos

**Solução:** A função `sanitize_text()` converte para latin-1. Caracteres Unicode podem não ser suportados.

---

## 📊 Tecnologias Utilizadas

| Tecnologia | Versão | Propósito |
|-----------|--------|----------|
| **Streamlit** | 1.32.0 | Framework web |
| **Gemini API** | 1.5 Flash | Geração e análise com IA |
| **Pandas** | 2.1.3 | Manipulação de dados |
| **Matplotlib** | 3.8.2 | Gráficos |
| **fpdf2** | 2.7.0 | Geração de PDFs |

---

## 📝 Licença

MIT License — Livre para usar, modificar e distribuir.

---

## 🤝 Suporte

Para problemas ou sugestões:

1. Verifique se sua API Key é válida
2. Certifique-se que `requirements.txt` está atualizado
3. Consulte [documentação Streamlit](https://docs.streamlit.io)
4. Consulte [documentação Gemini API](https://ai.google.dev/docs)

---

## 🎉 Bom uso!

A aplicação está **100% pronta para demonstrações comerciais e deploy em produção**.

Qualquer dúvida, consulte o código comentado nos ficheiros de serviços. Cada função tem docstrings detalhadas.

**Happy surveying! 🚀**
