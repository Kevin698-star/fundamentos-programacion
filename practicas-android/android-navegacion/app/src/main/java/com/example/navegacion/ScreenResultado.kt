package com.example.navegacion

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.navigation.NavController
import kotlin.math.pow

@Composable
fun ScreenResultado(navController: NavController, peso: Float, estatura: Float) {
    val imc = if (estatura > 0) peso / estatura.pow(2) else 0f
    val clasificacion = when {
        imc < 18.5 -> "Bajo peso"
        imc < 25 -> "Peso normal"
        imc < 30 -> "Sobrepeso"
        else -> "Obesidad"
    }

    Column(
        Modifier
            .fillMaxSize()
            .padding(16.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(text = "IMC", fontSize = 48.sp)
        Spacer(modifier = Modifier.height(16.dp))
        Text(text = "Su IMC es ${String.format("%.2f", imc)}", fontSize = 24.sp)
        Text(text = "Se clasifica como: $clasificacion", fontSize = 24.sp)
        Spacer(modifier = Modifier.height(32.dp))


        if (clasificacion != "Peso normal") {
            Button(onClick = {

                navController.navigate("planMejora/${imc}/${peso}/${estatura}")
            }) {
                Text(text = "PLAN MEJORA")
            }
            Spacer(modifier = Modifier.height(8.dp))
        }

        Button(onClick = {
            navController.popBackStack()
        }) {
            Text(text = "Regresar")
        }
    }
}