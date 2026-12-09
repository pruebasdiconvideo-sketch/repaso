def calcular_promedio(notas):
    """Calcula el promedio de una lista de calificaciones."""
    if not notas:
        return 0.0
    total = 0.0
    for nota in notas:
        if nota < 0 or nota > 20:
            raise ValueError("La nota debe estar entre 0 y 20")
        total += nota
    return round(total / len(notas), 2)


def determinar_condicion(promedio):
    """Determina la condicion academica segun el promedio."""
    if promedio >= 14:
        return "Aprobado"
    elif promedio >= 11:
        return "Recuperacion"
    return "Desaprobado"


def generar_reporte_estudiante(nombre, codigo, notas):
    """Genera un resumen de evaluacion para un estudiante."""
    if not nombre or not nombre.strip():
        raise ValueError("El nombre del estudiante es obligatorio")
    if not codigo or not codigo.strip():
        raise ValueError("El codigo del estudiante es obligatorio")

    promedio = calcular_promedio(notas)
    condicion = determinar_condicion(promedio)

    if condicion == "Aprobado":
        observacion = "Cumple con el rendimiento minimo requerido."
    elif condicion == "Recuperacion":
        observacion = "Requiere evaluacion complementaria."
    else:
        observacion = "Debe reforzar contenidos y repetir evaluacion."

    return {
        "codigo": codigo.strip().upper(),
        "estudiante": nombre.strip().title(),
        "promedio": promedio,
        "condicion": condicion,
        "observacion": observacion,
    }
