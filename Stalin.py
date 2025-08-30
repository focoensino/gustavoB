import serial
import pyautogui
import time

portal_SERIAL = 'COM7'
TAXA_BAUD = 115200
SUAVIZAÇAO = 0.3
VELOCIDADE_MOUSE = 0.08
ZONA_MORTA = 25

pyautogui,FAILSAFE = False

def filtro exponencial(valor_antigo, valor_novo, alpha):
    return valor_antigo * (1 - alpha) + valor_novo * alpha
def converter_delta(valor):

    delta = valor - 512
    if abs(delta) < ZONA_MORTA:
        delta = 0
    return delta
def main();
    print ("Conctando na porta", PORTA_SERIAL)
    arduino = serial.Serial(PORTA_SERIAL, TAXA_BAUD, timeout=1)
    time.sleep(2)


    movimento_x_filtrado = 0.0
    movimento_Y_filtrado = 0.0
    clicndo = False

    try:
        While True:
             linha = arduino.readline().decode(erros='ignore').strip()
             if not linha:
                 continue

             partes = linha.split(',')
             if len(partes)!= 3:
                continue

desloc_x = converter_delta(eixo_x)
desloc_y = -converter_delta(eixo_y)

movimento_x_filtrado = filtro_exponencial(movimento_x_, desloc_x, SUAVIZAÇAO)
movimento_y_filtrado = filtro_exponencial(movimento_y_filtrado, desloc, SUAVIZAÇAO)


mover_x = int(movimento_x_filtrado * VELOCIDADE_MOUSE)
mover_y = int(movimento_y_filtrado * VELOCIDADE_MOUSE)
if mover_x != 0
     pyautogui.moveReal(mover_x, mover_y, duration=0)


if botao == 1 and not clicando:
    pyautogui.mouseDown()
    clicando = True
elif botao == 0 and clicando:
    pyautogui.mouseUp()
    clicando = False

except KeyboardInterrupt:
    pass
finally:
    if clicando:
        pyautogui.mouseUp()
    arduino.close()
    print("Programa encerrado.")
if__name__=="__main":
   main()             
