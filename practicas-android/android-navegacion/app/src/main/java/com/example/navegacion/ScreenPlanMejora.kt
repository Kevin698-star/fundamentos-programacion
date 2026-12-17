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
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.navigation.NavController
import kotlin.math.pow

@Composable
fun ScreenPlanMejora(navController: NavController, imc: Float, peso: Float, estatura: Float) {
    val mensaje: String
    val IMC_NORMAL_MIN = 18.5f
    val IMC_NORMAL_MAX = 24.9f
    if (imc < IMC_NORMAL_MIN) {
        val pesoIdealMin = IMC_NORMAL_MIN * estatura.pow(2)
        val kgASubir = pesoIdealMin - peso
        mensaje = "Debe subir ${String.format("%.1f", kgASubir)} Kg para alcanzar un peso saludable."
    } else if (imc > IMC_NORMAL_MAX) {
        val pesoIdealMax = IMC_NORMAL_MAX * estatura.pow(2)
        val kgABajar = peso - pesoIdealMax
        mensaje = "Debe bajar ${String.format("%.1f", kgABajar)} Kg para alcanzar un peso saludable."
    } else {
        mensaje = "Su peso ya está en el rango normal."
    }

    Column(
        Modifier
            .fillMaxSize()
            .padding(16.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(text = "Plan de Mejora", fontSize = 32.sp)
        Spacer(modifier = Modifier.height(16.dp))
        Text(text = mensaje, fontSize = 24.sp, textAlign = TextAlign.Center)
        Spacer(modifier = Modifier.height(32.dp))
        Button(onClick = {

            navController.popBackStack("datos", inclusive = false)
        }) {
            Text(text = "Regresar ")
        }
    }
}
