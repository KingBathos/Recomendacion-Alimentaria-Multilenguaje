package app

import app.datos.Catalogo
import app.modelos.{Ingredientes, Usuario}
import app.servicios.MenuService

object Main extends App {

  val gabriel = Usuario(
    nombre = "Gabriel",
    dieta = "vegetariano",
    tiempoMax = 30,
    despensa = Ingredientes(List("pasta", "tomate", "queso", "huevo",
                                 "papa", "cebolla", "espinaca", "albahaca"))
  )

  val linea = "=" * 60
  println(linea)
  println(" Sistema Experto de Menu Semanal - Avance 1")
  println(linea)
  MenuService.mostrarUsuario(gabriel)

  val recomendados = MenuService.recomendar(gabriel, Catalogo.platillos)

  println("\n[1] PLATILLOS RECOMENDADOS:")
  recomendados match {
    case Nil   => println(" -> No hay platillos posibles con la despensa actual.")
    case lista => lista.foreach(p =>
                    println(f" -> ${p.nombre}%-26s (${p.tiempo}%2d min)"))
  }

  println("\n[2] MENU SEMANAL:")
  MenuService.menuSemanal(recomendados).foreach { case (dia, plato) =>
    println(f" ${dia}%-10s : $plato")
  }

  println("\n[3] PLATILLOS COMPATIBLES QUE NO SE PUEDEN PREPARAR (ingredientes faltantes):")
  val casiPosibles = Catalogo.platillos.filter(p =>
    MenuService.esApto(gabriel, p) &&
    MenuService.cabeEnTiempo(gabriel, p) &&
    !MenuService.tieneIngredientes(gabriel, p))
  casiPosibles.foreach { p =>
    println(s" -> ${p.nombre}: faltan ${MenuService.faltantes(gabriel, p).mkString(", ")}")
  }

  println("\n" + linea)
}
