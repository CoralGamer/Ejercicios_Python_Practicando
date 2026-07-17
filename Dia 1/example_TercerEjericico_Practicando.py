"""
Prueba de uso de funciones de input, para preguntar acciones, una pequeña y simple app
que pregunta al usuario su nombre, y luego le habla con nombre propio para solicitarle, si desea
que el "programa" le indique la fecha y luego hace lo mismo la hora, y con condicionales evalua
y si el usuario lo rechaza solo se despide.

"""
# Importamos los modulos
from datetime import datetime

# hacemos uso del input para que nos entregue el nombre y lo almacenamos en la variable y avisamos el status
n_usuario = input("¿COMO TE LLAMAS? Escribe tu nombre y presiona [enter] ==> ")
print(f"\n¡{n_usuario}!, Bonito nombre...")

# definiremos las variables que usaremos para saber la hora con los modulos
hora_act = datetime.now()
hora_dia = hora_act.hour

# Le preguntamos si desea que le indiquemos la fecha y luego la hora y si desea se la damos, o nos despedimos
# q = Question
fecha_q = input(f"{n_usuario}... ¿Quieres saber la fecha de hoy?, responde (y/n) ==> ")
if fecha_q.lower() == "y":
    print(f"La fecha de hoy es {hora_act.strftime('%d/%m/%Y')}.")
    hora_q = input(f"{n_usuario}... ¿Quisieras saber la hora tambien?, responde (y/n) ==>")    
        
    if hora_q.lower() == "y":
        print(f"La hora actual es {hora_act.strftime('%H:%M')}, gracias por usar nuestro servicio ;)")
    else:
        print("¿Quien quisiera saber solo la fecha y no la hora?, eso es raro ¡ADIOS!")
else:
    print(f"Que grosero/a... {n_usuario} ¡ADIOS!")
    
    
    
"""
Adios <3
""" 
