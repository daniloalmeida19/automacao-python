import pyautogui # este é para automatizar o teclado e mouse

import time # Este é tempo de espera para abrir o navegador

pyautogui.PAUSE = 0.5 # para fazer uma pausa de 0.5 segundos entre cada ação do pyautogui
link = "https://mail.google.com/mail/u/0/?hl=pt-BR#inbox" # para abrir o link do gmail
time.sleep(2) # fazer uma pausa de 2 segundos para abrir o navegador

# Passo a passo do seu programa
# passo 1: Abrir o navegador
# abri o menu iniciar

pyautogui.press('win') # para abrir o menu iniciar
pyautogui.write('chrome') # para abrir o navegador chrome
pyautogui.press('enter') # para abrir o navegador
time.sleep(2) # esperar 2 segundos para o navegador abrir
pyautogui.write(link) # escrever o link do gmail
pyautogui.press('tab') # passar para o proximo campo
pyautogui.press('enter') # apertar enter para abrir o link