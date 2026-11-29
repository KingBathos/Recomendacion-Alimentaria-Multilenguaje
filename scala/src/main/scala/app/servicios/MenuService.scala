package app.servicios

import app.modelos.{Platillo, Usuario}

object MenuService {

  val dias: List[String] =
    List("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo")

  // Pattern matching sobre una tupla: ¿el tipo de platillo respeta la dieta?
  def compatible(dieta: String, tipo: String): Boolean = (dieta, tipo) match {
    case ("omnivoro", _)             => true
    case ("vegetariano", "omnivoro") => false
    case ("vegetariano", _)          => true
    case ("vegano", "vegano")        => true
    case _                           => false
  }

  def esApto(u: Usuario, p: Platillo): Boolean = u.dieta match {
    case "sin_gluten"      => p.sinGluten
    case "bajo_en_glucosa" => List(
      "ensalada_quinua", "sopa_lentejas", "ceviche_pescado", "crema_de_zapallo",
      "salteado_de_champinones", "guiso_de_garbanzos", "pescado_a_la_plancha",
      "ensalada_de_palta_y_tomate", "quinua_con_verduras", "tortilla_de_espinaca"
    ).contains(p.nombre.toLowerCase.replace(" ", "_"))
    case dieta             => compatible(dieta, p.tipo)
  }

  // Función anónima asignada a un val
  val cabeEnTiempo: (Usuario, Platillo) => Boolean =
    (u, p) => p.tiempo <= u.tiempoMax

  def faltantes(u: Usuario, p: Platillo): List[String] =
    p.requeridos.filterNot(ing => u.despensa.lista.contains(ing))

  def tieneIngredientes(u: Usuario, p: Platillo): Boolean =
    faltantes(u, p).isEmpty

  // Función genérica de orden superior: sirve para cualquier tipo T
  def filtrar[T](lista: List[T])(criterio: T => Boolean): List[T] =
    lista.filter(criterio)

  def recomendar(u: Usuario, catalogo: List[Platillo]): List[Platillo] = {
    val criterios: List[Platillo => Boolean] = List(
      p => esApto(u, p),
      p => cabeEnTiempo(u, p),
      p => tieneIngredientes(u, p)
    )
    filtrar(catalogo)(p => criterios.forall(c => c(p))).sortBy(_.tiempo)
  }

  // Reparte los platillos recomendados en los 7 días de la semana
  def menuSemanal(platos: List[Platillo]): List[(String, String)] = platos match {
    case Nil => Nil
    case _   => dias.zipWithIndex.map { case (dia, i) =>
                  (dia, platos(i % platos.length).nombre) }
  }

  def mostrarUsuario(u: Usuario): Unit = {
    println(s"Usuario: ${u.nombre}")
    println(s"Dieta: ${u.dieta}")
    println(s"Tiempo maximo por comida: ${u.tiempoMax} min")
    println(s"Ingredientes disponibles: ${u.despensa.lista.mkString(", ")}")
  }
}
