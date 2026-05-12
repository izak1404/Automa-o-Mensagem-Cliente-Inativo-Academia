import pandas as pd
import time
import random
import urllib.parse
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# 1. Configurações de Caminho (Pasta: academia)
# O script identifica automaticamente a pasta onde está salvo
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
NOME_ARQUIVO = 'FiltroClientes (1).xlsx'
CAMINHO_PLANILHA = os.path.join(diretorio_atual, NOME_ARQUIVO)

def gerar_mensagem(nome_cliente):
    return (
        f"Oiii {nome_cliente}, tudo bem? 😊\n\n"
        f"Sentimos sua falta aqui na academia…\n"
        f"Percebemos que você está há um tempinho afastado e resolvemos mandar essa mensagem porque nos preocupamos com você.\n\n"
        f"Sabemos que a rotina às vezes fica corrida, mas queremos lembrar que cuidar da saúde e do bem estar faz toda diferença, e estaremos aqui para te apoiar no que precisar.\n\n"
        f"Sua presença faz falta no nosso ambiente! Esperamos te ver novamente em breve para continuar sua evolução junto com a gente. ⚡️\n"
        f"Se precisar de ajuda para voltar, ajustar treinos ou retomar o ritmo, pode contar conosco.\n"
        f"Estamos te esperando! 🫵"
    )

def formatar_numero(numero):
    num = ''.join(filter(str.isdigit, str(numero)))
    if not num.startswith('55'):
        num = '55' + num
    return num

def enviar_mensagens():
    if not os.path.exists(CAMINHO_PLANILHA):
        print(f"Erro: Planilha '{NOME_ARQUIVO}' não encontrada.")
        print("Certifique-se de que o arquivo está na pasta 'academia'.")
        return

    df = pd.read_excel(CAMINHO_PLANILHA)
    
    # Configuração do Selenium
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://web.whatsapp.com")
    
    print("\n--- AGUARDANDO LOGIN ---")
    input("Escaneie o QR Code e aperte ENTER para começar...")

    for index, row in df.iterrows():
        primeiro_nome = str(row['Nome']).split()[0].capitalize()
        numero_bruto = str(row['Nº do celular'])
        celular = formatar_numero(numero_bruto)
        
        mensagem = gerar_mensagem(primeiro_nome)
        texto_url = urllib.parse.quote(mensagem)
        
        url = f"https://web.whatsapp.com/send?phone={celular}&text={texto_url}"
        
        print(f"[{index + 1}/{len(df)}] Enviando para: {primeiro_nome}...")
        
        try:
            driver.get(url)
            time.sleep(18) # Espera o WhatsApp carregar
            
            campo_texto = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
            campo_texto.send_keys(Keys.ENTER)
            time.sleep(2)
        except Exception:
            print(f"Erro ao enviar para {primeiro_nome}. Pulando...")
            continue

        # Delays de segurança
        intervalo = random.randint(45, 90)
        if (index + 1) % 10 == 0 and (index + 1) < len(df):
            pausa = random.randint(300, 600)
            print(f"Pausa de segurança: {pausa // 60} minutos...")
            time.sleep(pausa)
        else:
            time.sleep(intervalo)

    driver.quit()

if __name__ == "__main__":
    enviar_mensagens()