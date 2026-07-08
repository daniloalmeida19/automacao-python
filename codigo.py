import pyautogui # este é para automatizar o teclado e mouse

import time # Este é tempo de espera para abrir o navegador

pyautogui.PAUSE = 0.5
link = "https://mail.google.com/mail/u/0/?hl=pt-BR#inbox"
time.sleep(2) 
# fazer uma pausa de 2 segundos para abrir o navegador

# Passo a passo do seu programa
# passo 1: Abrir o navegador
# abri o menu iniciar
pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')
pyautogui.write(link)
pyautogui.press('enter')