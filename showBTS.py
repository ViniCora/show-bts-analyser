import requests
from bs4 import BeautifulSoup
import time
import smtplib
from email.mime.text import MIMEText

# ==============================
# CONFIG
# ==============================

URL_LISTA = "https://www.ticketmaster.com.br/event/bts-boxoffice-reservation"
URL_31 = "https://www.ticketmaster.com.br/event/venda-geral-bts-world-tour-arirang-31-10"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

EMAIL_REMETENTE = "viniciuscoradassi@gmail.com"
EMAIL_SENHA = "mrhf lipi emor xbbk"
EMAIL_DESTINO = "dudavilha414@gmail.com"

INTERVALO = 10  # segundos


# ==============================
# EMAIL
# ==============================

def enviar_email(mensagem):
    msg = MIMEText(mensagem)
    msg["Subject"] = "🔥 SHOW DO BTS NÃO ESTÁ ESGOTADO CORRE! Ingresso disponível!"
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = EMAIL_DESTINO

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_REMETENTE, EMAIL_SENHA)
        server.send_message(msg)


# ==============================
# VERIFICA LISTA (3 primeiros)
# ==============================

def verificar_lista():
    response = requests.get(URL_LISTA, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    tickets = soup.select(".tmpe-desktop-view .tmpe-ticket-item")
    primeiros = tickets[1:3]

    for ticket in primeiros:
        status = ticket.select_one(".tmpe-status-badge span:last-child")

        if status:
            texto = status.get_text(strip=True).lower()

            if texto != "esgotado":
                data = ticket.select_one(".tmpe-date-text").text.strip()
                print(f"🔥 Lista indica disponível: {data}")
                return True

    return False


# ==============================
# VERIFICA PÁGINA DO DIA 31
# ==============================

def verificar_dia_31():
    response = requests.get(URL_31, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    status_div = soup.select_one(".event-status")

    if not status_div:
        return True

    texto = status_div.get_text(strip=True).lower()

    if "esgotado" not in texto:
        return True

    return False


# ==============================
# LOOP PRINCIPAL
# ==============================

def monitorar():
    ja_notificado = False

    while True:
        try:
            lista_ok = verificar_lista()
            dia_ok = verificar_dia_31()

            if lista_ok or dia_ok:
                if not ja_notificado:
                    mensagem = "🔥 Ingresso disponível para BTS 31/10!\nCorre!"
                    enviar_email(mensagem)
                    print("📧 Email enviado!")
                    ja_notificado = True

        except Exception as e:
            print("Erro:", e)

        time.sleep(INTERVALO)


# ==============================
# START
# ==============================

if __name__ == "__main__":
    monitorar()