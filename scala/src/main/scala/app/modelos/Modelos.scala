package app.modelos

// Lista de ingredientes que el usuario tiene en casa
case class Ingredientes(lista: List[String])

// Perfil del usuario: restricción alimentaria, tiempo y despensa
case class Usuario(
    nombre: String,
    dieta: String,          // vegano | vegetariano | sin_gluten | omnivoro
    tiempoMax: Int,         // minutos disponibles para cocinar
    despensa: Ingredientes
)

// Platillo del catálogo
case class Platillo(
    nombre: String,
    tipo: String,           // vegano | vegetariano | omnivoro
    sinGluten: Boolean,
    tiempo: Int,            // minutos de preparación
    requeridos: List[String]
)
