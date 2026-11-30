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
      List("arroz", "pollo", "arveja", "zanahoria")),
    Platillo("Ceviche de pescado", "omnivoro", true, 15,
      List("pescado", "limon", "cebolla", "aji_amarillo")),
    Platillo("Crema de zapallo", "vegetariano", true, 25,
      List("zapallo", "leche", "queso", "cebolla")),
    Platillo("Salteado de champiñones", "vegano", true, 15,
      List("champiñones", "cebolla", "tomate", "aceite")),
    Platillo("Guiso de garbanzos", "vegano", true, 35,
      List("garbanzos", "espinaca", "tomate", "zanahoria")),
    Platillo("Pescado a la plancha", "omnivoro", true, 20,
      List("pescado", "limon", "ajo", "aceite")),
    Platillo("Pastel de papa", "vegetariano", true, 45,
      List("papa", "queso", "leche", "huevo")),
    Platillo("Ensalada de palta y tomate", "vegano", true, 10,
      List("palta", "tomate", "cebolla", "limon")),
    Platillo("Pollo al horno con papas", "omnivoro", true, 45,
      List("pollo", "papa", "oregano", "ajo")),
    Platillo("Quinua con verduras salteadas", "vegano", true, 25,
      List("quinua", "brocoli", "zanahoria", "choclo")),
    Platillo("Estofado de carne", "omnivoro", true, 50,
      List("carne", "papa", "zanahoria", "arveja")),
    Platillo("Tortilla de espinaca", "vegetariano", true, 15,
      List("espinaca", "huevo", "cebolla", "queso"))
  )
}
