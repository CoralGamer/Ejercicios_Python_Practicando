"""
En este ejercicio trato de guiarme del material universitario compartido por
la Fundacion UNIR, en el que pues se reta a mejorar el tipico primer programa de 
Hola Mundo, haciendo uso de importaciones de modulos, generando un dato a traves 
de la funcion input del usuario, estructuras condicionales, manipulacion de fechas y horas,
listas y seleccion aleatoria de elementos, formateo de cadenas con f-string para las concatenaciones
en los prints

"""

# Mejorando el Mensaje de Bienvenida
import random
from datetime import datetime

# Obtener informacion del sistema
nombre_usuario = input("¿Cual es tu nombre? Escribelo y presiona [Intro] ==> ")

# Obtener la hora actual
hora_actual = datetime.now()
hora_del_dia = hora_actual.hour

# Determinar el saludo segun la hora 
if 5 <= hora_del_dia < 12:
    saludo = "Buenos Dias"
elif 12 <= hora_del_dia < 20:
    saludo = "Buenas Tardes"
else: 
    saludo = "Buenas Noches"
    
# Lista de Mensajes Motivacionales

mensajes = [
    "Hoy puedes ser mejor, solo abrazate y estaras bien",
    "Cuando te sientas solo y triste, agradece a Dios por todo el camino que has seguido",
    "Cuando te lastimen, no estalles, solo calla y di 77 veces 7 y sonrieles"
    "Du bist gut genug"    
]

# Seleccionar un mensaje motivacional aleatorio
mensaje_aleatorio = random.choice(mensajes)

# Lista de despedidas
despedidas = [
    "No lo olvides, puedes con todo",
    "Saldras de esta situacion triunfante",
    "No te rindas lo lograras",
    "Arriba esa sonrisa, el mundo no se hizo para verte triste"
]

# Seleccionar un mensaje de despedida aleatorio
mensaje_despedida_ale = random.choice(despedidas)

# Mostrar el mensaje personalizado 
print(f"\n¡{saludo}, {nombre_usuario}!")
print(f"Hoy es {hora_actual.strftime('%d/%m/%Y')} y son las {hora_actual.strftime('%H:%H')}.")
print(f"\nMensaje para ti: {mensaje_aleatorio}")
print(f"\n¡Bienvenido/a al mundo de Python {nombre_usuario}! {mensaje_despedida_ale}.")