# 🚀 Guia de Deployment — Streamlit Community Cloud

Este documento contém instruções **passo a passo** para fazer deploy da aplicação no Streamlit Community Cloud.

---

## ✅ Pré-requisitos

- Conta GitHub (gratuita)
- API Key do Gemini (gratuita)
- Repositório Git

---

## 📋 Passo 1: Prepare o Repositório GitHub

### 1.1 Criar repositório GitHub

1. Aceda a [https://github.com/new](https://github.com/new)
2. **Repository name:** `survey-ai-app`
3. **Description:** "AI Survey Generator with Gemini and Streamlit"
4. **Public:** Selecione "Public"
5. Clique em **Create repository**

### 1.2 Clone o repositório localmente

```bash
git clone https://github.com/seu_usuario/survey-ai-app.git
cd survey-ai-app
```

### 1.3 Copie todos os ficheiros do projeto

Certifique-se que tem:
```
survey-ai-app/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── services/
│   ├── gemini_service.py
│   ├── survey_service.py
│   └── analysis_service.py
└── utils/
    ├── json_utils.py
    ├── pdf_generator.py
    └── chart_generator.py
```

### 1.4 Envie para GitHub

```bash
git add .
git commit -m "Initial commit: AI Survey Generator"
git push -u origin main
```

Aguarde alguns segundos e confirme que todos os ficheiros estão no GitHub.

---

## 🌐 Passo 2: Deploy no Streamlit Community Cloud

### 2.1 Aceda ao Streamlit Cloud

1. Abra [https://streamlit.io/cloud](https://streamlit.io/cloud)
2. Clique em **Sign in** (canto superior direito)
3. Selecione **Sign in with GitHub**
4. Autorize o Streamlit

### 2.2 Create a new app

1. Após login, clique em **New app** (botão azul)
2. Selecione:
   - **Repository:** `seu_usuario/survey-ai-app`
   - **Branch:** `main`
   - **Main file path:** `app.py`
3. Clique em **Deploy**

A aplicação começará a fazer build. Isto pode demorar 2-3 minutos.

### 2.3 Verificar Deploy

Quando vir ✅ "Your app is ready!", significa que foi deployada com sucesso!

A URL será: `https://seu_usuario-survey-ai-app.streamlit.app/`

---

## 🔐 Passo 3: Configure API Key (Secrets)

Esta é a **parte mais importante** para a aplicação funcionar!

### 3.1 Abra Settings

1. Na página da sua aplicação, clique em **⋮** (menu de 3 pontos, canto superior direito)
2. Clique em **Settings**

### 3.2 Adicione o Secret

1. Clique na aba **Secrets**
2. Copie e cole o seguinte:

```toml
GEMINI_API_KEY = "sua_chave_do_gemini_aqui"
```

**Substitua `"sua_chave_do_gemini_aqui"`** com sua verdadeira chave (obtém em [https://aistudio.google.com](https://aistudio.google.com))

3. Clique em **Save**

⚠️ **Importante:** Os secrets **nunca** aparecem no GitHub. São armazenados de forma segura no Streamlit Cloud.

### 3.3 Recarregar aplicação

Após salvar, a aplicação recarregará automaticamente com o secret configurado.

---

## ✨ Passo 4: Teste a Aplicação

1. Aceda à URL da sua aplicação
2. No painel lateral, verifique se a API Key está "✅ configurada"
3. Na área principal, descreva um objetivo para o inquérito
4. Clique em **"🔮 Gerar Inquérito"**
5. Aguarde alguns segundos
6. Se vir um formulário com perguntas, parabéns! 🎉

---

## 🐛 Troubleshooting Deployment

### Problema: "Import error" ou "Module not found"

**Solução:** Verifique se `requirements.txt` está no repositório com:

```
streamlit==1.32.0
google-generativeai==0.3.0
pandas==2.1.3
matplotlib==3.8.2
fpdf2==2.7.0
```

Faça push de novo para GitHub:
```bash
git add requirements.txt
git commit -m "Fix requirements"
git push
```

### Problema: "API Key não configurada"

**Solução:** Verifique em Settings > Secrets se adicionou corretamente.

A sintaxe deve ser exatamente:
```toml
GEMINI_API_KEY = "sua_chave"
```

(não use aspas duplas ou outros formatos)

### Problema: "CORS error" ou "Request failed"

**Solução:** Reinicie a aplicação:
1. Clique em **⋮** > **Reboot app**
2. Aguarde alguns segundos
3. Atualize a página (`Ctrl+R`)

### Problema: "Streamlit was not found"

**Solução:** Certifique-se que:
1. `app.py` está no **raiz do repositório**
2. `requirements.txt` está no **raiz do repositório**
3. Fez push de todos os ficheiros

---

## 📈 Monitorar Aplicação

### Ver logs

1. Na página da aplicação, clique em **⋮** > **View logs**
2. Pode ver erros, avisos e informações do deployment

### Reiniciar app

1. Clique em **⋮** > **Reboot app**
2. Aguarde recarregamento

### Limpar cache

1. Clique em **⋮** > **Clear cache**
2. A aplicação recarregará sem dados anteriores

---

## 🔄 Atualizar Aplicação

Para fazer alterações ao código:

### 1. Modifique localmente

```bash
# Faça alterações aos ficheiros
nano app.py  # ou editor preferido
```

### 2. Comit e push

```bash
git add .
git commit -m "Descrição das alterações"
git push origin main
```

### 3. Deploy automático

O Streamlit Cloud detectará a mudança e fará redeployment automaticamente (2-3 minutos).

---

## 📊 Integração com Google Analytics (Opcional)

Para rastrear visitantes:

1. Crie conta em [https://analytics.google.com](https://analytics.google.com)
2. Obtenha ID de rastreamento (formato: GA-XXXXXXXXX-X)
3. Adicione ao `app.py`:

```python
import streamlit as st

# No topo
st.markdown("""
<script>
(function(i,s,o,g,r,a,m){i['GoogleAnalyticsObject']=r;i[r]=i[r]||function(){
(i[r].q=i[r].q||[]).push(arguments)},i[r].l=1*new Date();a=s.createElement(o),
m=s.getElementsByTagName(o)[0];a.async=1;a.src=g;m.parentNode.insertBefore(a,m)
})(window,document,'script','//www.google-analytics.com/analytics.js','ga');
ga('create', 'GA-XXXXXXXXX-X', 'auto');
ga('send', 'pageview');
</script>
""", unsafe_allow_html=True)
```

---

## 🎓 Boas Práticas

✅ **DO:**
- Manter `requirements.txt` sempre atualizado
- Testar localmente antes de fazer push
- Adicionar comentários ao código
- Usar versionamento semântico (v1.0, v1.1, etc)

❌ **DON'T:**
- Comitar secrets ou API keys
- Usar `git add .` sem revisar ficheiros
- Fazer push de ficheiros `.pyc` ou `__pycache__`
- Guardar dados sensíveis em variáveis globais

---

## 📞 Suporte

Se tiver dúvidas:

1. Consulte [Streamlit Docs](https://docs.streamlit.io)
2. Consulte [Gemini API Docs](https://ai.google.dev/docs)
3. Abra uma issue no GitHub
4. Verifique logs em Settings > View logs

---

## 🎉 Sucesso!

Sua aplicação está agora **LIVE** 🚀

Partilhe o link com clientes e amigos!

URL: `https://seu_usuario-survey-ai-app.streamlit.app/`
