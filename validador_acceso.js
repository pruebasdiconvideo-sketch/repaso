function validarCredenciales(usuario, contrasena) {
  if (!usuario || typeof usuario !== "string" || usuario.trim() === "") {
    return { valido: false, motivo: "Usuario obligatorio" };
  }

  if (!contrasena || typeof contrasena !== "string") {
    return { valido: false, motivo: "Contrasena obligatoria" };
  }

  if (contrasena.trim().length < 6) {
    return { valido: false, motivo: "La contrasena debe tener al menos 6 caracteres" };
  }

  return {
    valido: true,
    usuario: usuario.trim().toLowerCase(),
    motivo: "Acceso permitido"
  };
}

module.exports = { validarCredenciales };
