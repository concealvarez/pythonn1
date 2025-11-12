pregunta = int(input("¿Cuánto falta para el vencimiento de la cuota? "))

a_vencer = 0 < pregunta <= 5
vencida = pregunta <= 0

if vencida:
    print("La cuota está vencida.")
elif a_vencer:
    print("La cuota está a punto de vencer.")
else:
    print("La cuota no está próxima a vencer.")
