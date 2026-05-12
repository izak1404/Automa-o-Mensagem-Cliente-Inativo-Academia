# Automação de Reativação - Academia 🏋️‍♂️

Script em Python para automação de mensagens de marketing e reativação de alunos inativos via WhatsApp Web.

## ✨ Funcionalidades
- Leitura de base de dados em Excel (.xlsx).
- Tratamento de nomes (Primeiro nome com Capitalize).
- Sistema de **Delays Randômicos** e **Pausas de Descanso** para evitar banimento.
- Interface automatizada via Selenium.

## 🚀 Como usar
1. Clone o repo.
2. Instale as dependências: `pip install pandas selenium webdriver-manager openpyxl`.
3. Adicione sua planilha com as colunas `Nome` e `Nº do celular`.
4. Execute: `python automacao_whatsapp.py`.