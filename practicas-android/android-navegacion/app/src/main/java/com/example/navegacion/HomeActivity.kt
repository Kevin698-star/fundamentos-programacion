package com.example.navegacion

import androidx.compose.runtime.Composable
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import androidx.navigation.NavType
import androidx.navigation.navArgument

@Composable
fun AppIMC() {
    val navController = rememberNavController()
    NavHost(navController = navController, startDestination = "datos") {
        composable("datos") {
            ScreenDatos(navController = navController)
        }
        composable(
            "resultado/{peso}/{estatura}",
            arguments = listOf(
                navArgument("peso") { type = NavType.FloatType },
                navArgument("estatura") { type = NavType.FloatType }
            )
        ) { backStackEntry ->
            val peso = backStackEntry.arguments?.getFloat("peso") ?: 0f
            val estatura = backStackEntry.arguments?.getFloat("estatura") ?: 0f
            ScreenResultado(navController = navController, peso = peso, estatura = estatura)
        }
        composable(
            "planMejora/{imc}/{peso}/{estatura}", // Nueva ruta con argumentos
            arguments = listOf(
                navArgument("imc") { type = NavType.FloatType },
                navArgument("peso") { type = NavType.FloatType },
                navArgument("estatura") { type = NavType.FloatType }
            )
        ) { backStackEntry ->
            val imc = backStackEntry.arguments?.getFloat("imc") ?: 0f
            val peso = backStackEntry.arguments?.getFloat("peso") ?: 0f
            val estatura = backStackEntry.arguments?.getFloat("estatura") ?: 0f
            ScreenPlanMejora(navController = navController, imc = imc, peso = peso, estatura = estatura)
        }
    }
}