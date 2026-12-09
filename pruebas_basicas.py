from sistema_calidad import calcular_promedio, determinar_condicion, generar_reporte_estudiante


def probar_flujo_completo():
    resultado = generar_reporte_estudiante("ana lopez", "u202601", [15, 16, 14])
    assert resultado["promedio"] == 15.0
    assert resultado["condicion"] == "Aprobado"
    assert determinar_condicion(12) == "Recuperacion"
    assert calcular_promedio([]) == 0.0
    print("Pruebas unitarias ejecutadas correctamente.")


if __name__ == "__main__":
    probar_flujo_completo()
