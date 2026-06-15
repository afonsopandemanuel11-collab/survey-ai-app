# ⚡ Quick Start — 5 Minutos

Comece com a aplicação em **menos de 5 minutos**.

---

## 1️⃣ Executar Localmente (Desenvolvimento)

### Windows (PowerShell)

```powershell
# Criar ambiente virtual
python -m venv venv
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Configurar API Key
$env:GEMINI_API_KEY = "sua_chave_aqui"

# Executar
streamlit run app.py
```

### Mac/Linux (Bash)

```bash
# Criar ambiente virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Configurar API Key
export GEMINI_API_KEY="sua_chave_aqui"

# Executar
streamlit run app.py
```

**Resultado:** Aplicação abre em `http://localhost:8501`

---

## 2️⃣ Deploy no Streamlit Cloud (5 minutos)

### A. Prepare GitHub

```bash
git add .
git commit -m "Deploy AI Survey Generator"
git push origin main
```

### B. Aceda ao Streamlit Cloud

1. Abra https://streamlit.io/cloud
2. Clique **Sign in with GitHub**
3. Clique **New app**
4. Selecione seu repositório
5. **Main file:** `app.py`
6. Clique **Deploy** ✅

### C. Configure Secrets (CRÍTICO!)

1. Na página da app, clique **⋮** (menu)
2. Clique **Settings**
3. Aba **Secrets**
4. Cole exatamente:

```toml
GEMINI_API_KEY = "sua_chave_do_gemini_aqui"
```

5. Clique **Save**

**Pronto!** Sua aplicação está **LIVE** 🚀

---

## 3️⃣ Primeiro Teste

### No formulário:

1. **Objetivo:** "Avaliação de satisfação de clientes"
2. **Botão:** Clique em **🔮 Gerar Inquérito**
3. **Aguarde:** 2-5 segundos
4. **Sucesso!** ✅ Verá um formulário com perguntas

---

## 4️⃣ Gerar Análises

1. Clique em **🚀 Gerar 50 Respostas**
2. Clique em **🤖 Gerar Relatório Executivo**
3. Clique em **📥 Descarregar Relatório (PDF)**

**Pronto!** Tem um relatório profissional em PDF 📄

---

## 📝 Ficheiros Principais

| Ficheiro | Função |
|---------|--------|
| `app.py` | Interface Streamlit |
| `services/gemini_service.py` | IA (gera inquéritos + relatórios) |
| `utils/json_utils.py` | Limpa respostas do Gemini |
| `utils/pdf_generator.py` | Cria PDFs profissionais |
| `requirements.txt` | Dependências Python |

---

## 🔑 Obter API Key (30 segundos)

1. Abra https://aistudio.google.com
2. Clique **Get API Key** (canto superior direito)
3. Clique **Create API Key**
4. Copie (Ctrl+C)
5. Cole em `GEMINI_API_KEY`

---

## ✅ Checklist Deployment

- [ ] Código enviado para GitHub (`git push`)
- [ ] Aplicação deployada no Streamlit Cloud
- [ ] API Key adicionada em Secrets
- [ ] Aplicação recarregou com sucesso
- [ ] Teste: Gerar inquérito funciona
- [ ] Teste: Gerar relatório PDF funciona

---

## 🆘 Se algo não funcionar

### "API Key não configurada"
→ Verifique em **Settings > Secrets** se adicionou corretamente

### "Module not found"
→ Verifique se `requirements.txt` está no repositório

### "JSON inválido"
→ Reinicie com **⋮ > Reboot app**

### "Gráficos não aparecem"
→ Atualize a página com `Ctrl+R`

---

## 🚀 Próximos Passos

- Personalize perguntas do inquérito
- Adicione logo da empresa
- Configure Google Analytics
- Integre com ferramentas externas
- Monetize com Streamlit Hosting

---

## 📞 Documentação Completa

- 📘 [README.md](README.md) — Visão completa
- 🚀 [DEPLOYMENT.md](DEPLOYMENT.md) — Deploy detalhado
- 💻 [Streamlit Docs](https://docs.streamlit.io)
- 🤖 [Gemini Docs](https://ai.google.dev)

---

## 🎉 Sucesso!

Sua aplicação deve estar funcionando agora.

Se tiver dúvidas, reveja os ficheiros `.md` acima ou consulte a documentação oficial.

**Happy surveying!** 📋✨
