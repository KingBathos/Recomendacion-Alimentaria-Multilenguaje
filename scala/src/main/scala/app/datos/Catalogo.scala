package app.datos

import app.modelos.Platillo

object Catalogo {
  val platillos: List[Platillo] = List(
    Platillo("Pasta a la napolitana", "vegetariano", false, 20,
      List("pasta", "tomate", "queso")),
    Platillo("Ensalada de quinua", "vegano", true, 15,
      List("quinua", "tomate", "palta", "limon")),
    Platillo("Arroz chaufa de verduras", "vegano", false, 25,
      List("arroz", "zanahoria", "sillao", "cebolla")),
    Platillo("Tortilla de verduras", "vegetariano", true, 20,
      List("huevo", "papa", "cebolla")),
    Platillo("Lomo saltado", "omnivoro", false, 30,
      List("carne", "cebolla", "tomate", "papa")),
    Platillo("Aji de gallina", "omnivoro", false, 45,
      List("pollo", "pan", "aji_amarillo", "leche")),
    Platillo("Sopa de lentejas", "vegano", true, 40,
      List("lentejas", "zanahoria", "cebolla")),
    Platillo("Tallarines verdes", "vegetariano", false, 30,
      List("pasta", "espinaca", "queso", "albahaca")),
    Platillo("Arroz con pollo", "omnivoro", false, 40,
      List("arroz", "pollo", "arveja", "zanahoria"))
  )
}
