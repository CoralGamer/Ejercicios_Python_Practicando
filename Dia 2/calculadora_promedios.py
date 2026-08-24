# Por buenas practicas y para la posteridad (repasarlo) añadire comentarios de lo que hice
# definicion de funcion para solicitar el ingreso de las materias y las respectivas calificaciones, 
# con un bucle que recibe los datos y los convierte en su valor deseado final, flotantes con 1 decimal
# y cierra el bucle con un checker para confirmar si el usuario desea añadir mas materias, si no, rompe el bucle

def ingresar_calificaciones():
    nombre_materias = []
    calificaciones = []
    while True:
      materia = input("Añade la materia que desea evaluar: ") 
      try:
          calificacion = float(input("Añade la calificacion que tendra en esta materia:  "))
      except ValueError:
          print("¡Eso no es un numero valido! Por favor intenta de nuevo")
          continue
      if calificacion >= 0 and calificacion <= 10:
        nombre_materias.append(materia)
        calificacion_numero = round(calificacion, 1)
        calificaciones.append(calificacion_numero)
      else: 
        print("¡La calificacion asignada debe ser un numero entre el 0 y 10!")
        
      añadir_materias = input("¿Desea añadir otra materia? s/n => ")
      añadir_materias = añadir_materias.lower()
      if añadir_materias == "n":
        break
    return nombre_materias, calificaciones 

# Se crea una funcion donde se calcula el promedio, llamando los valores depositados en la lista de calificaciones
# Se verifica en un if, si la cantidad es igual a 0 es 0, en el caso de que el usuario logre saltarse los imputs de atras sin colocar ninguna materia o valor. 
# Y finaliza con la operacion matematica y el retorno de su resultado.

def calcular_promedio(calificaciones):
    if len(calificaciones) == 0:
      return 0
    else: 
      promedio = sum(calificaciones) / len(calificaciones)
      return promedio
    
# Se definio la funcion con 2 parametros en ella, el primero es la lista de las calificaciones y el segundo es un variable de umbral con un 5, predefinido.
# Se crearon las listas vacias de aprobados y reprobados para ser rellenadas por el bucle for.
# este bucle compara la nota de cada indice dentro de las calificaciones y si es mayor o igual que el umbral entonces guarda ese dato en la lista de aprobados, de lo contrario en la de reprobados.
# finalmente regresa las 2 listas con sus valores.

def determinar_estado(calificaciones, umbral=5.0):
    aprobados = []
    reprobados = []
    for indice, nota in enumerate(calificaciones):
      if nota >= umbral:
        aprobados.append(indice)
      else: 
        reprobados.append(indice)
    return aprobados, reprobados    

# Se crea aqui la funcion para encontrar los extremos, es decir cual seria la materia con mejor calificacion y cual seria la materia con peor calificacion
def encontrar_extremos(calificaciones):
    if len(calificaciones) == 0: 
      return None, None
    else:
      calificacion_mas_alta = max(calificaciones)
      indice_mas_alta = calificaciones.index(calificacion_mas_alta)
      
      calificacion_mas_baja = min(calificaciones)
      indice_mas_baja = calificaciones.index(calificacion_mas_baja)
      
      return indice_mas_alta, indice_mas_baja

# se define la funcion main que es por medio de la cual correra todo el sistema, redefiniendo variables y haciendo llamado alas funciones
# que previamente se definieron, comprobando una vez mas que el usuario no se salte el sistema sino hay respuesta
# y en caso de validarse que de como retorno el resultado de la calculadora de promedios
    
def main():
  nombres_dematerias, valor_calificaciones = ingresar_calificaciones()

  if len(nombres_dematerias) == 0:
    print("No ha ingresado ningun valor \nSaliendo del Programa...")
    return
  else: 
    promedio_general = calcular_promedio(valor_calificaciones)
    indices_aprobados, indices_desaprobados = determinar_estado(valor_calificaciones)
    ind_max, ind_min = encontrar_extremos(valor_calificaciones)
# cree las nuevas listas vacias para modificarlas con los for que puse luego
    nombres_aprobados = []
    nombres_desaprobados = []
# Añadi este Ciclo For donde paso los nombres de las materias para asi obtener las en los indices aprobados y lo mismo pero para el de los indices desaprobados
    for i in indices_aprobados:
      nombre_materia = nombres_dematerias[i]
      nombres_aprobados.append(nombre_materia)
    for i in indices_desaprobados:
      nombre_materia2 = nombres_dematerias[i]
      nombres_desaprobados.append(nombre_materia2)
# Añadi este otro Ciclo For para enumerar segun el indice cada una de las materias y pasarlas con una mejor estetica en el resultado     
    print("\n \n RESUMEN DEL CALCULO \n")    
    for indice, materia in enumerate(nombres_dematerias):
        # añadi un espaciado necesario para que el resumen se de por debajo de este
        print(f"Materia: {materia} - Calificacion: {valor_calificaciones[indice]}")
    print(f"El promedio general de las notas proporcionadas es {promedio_general}")
    print(f"Las materias aprobadas fueron: [{nombres_aprobados}]. \nLas materias reprobadas fueron: [{nombres_desaprobados}].")
    print(f"La materia con mejor calificacion fue {nombres_dematerias[ind_max]} con una nota de {valor_calificaciones[ind_max]}")
    print(f"La materia con peor calificacion fue {nombres_dematerias[ind_min]} con una nota de {valor_calificaciones[ind_min]}")

# inicializador de la aplicacion 

if __name__ == "__main__":
    main()