package com.example.taller1

import android.os.Bundle
import android.util.Log // Importación añadida
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable // Importación añadida (si no está ya)
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.wrapContentSize
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            MiPreview()

        }
    }
}

@Composable
fun MiTexto(txt: String) {
    Text(
        modifier = Modifier
            .wrapContentSize()
            .background(Color.Blue)
            .clickable {
                Log.d("MiTexto", "Texto clickeado: $txt")
            },
        text = txt,
        color = Color.Red,
        fontSize = 60.sp,
        fontWeight = FontWeight.Bold
    )
}
@Composable
fun MiTexto2(txt: String) {
    Text(
        modifier = Modifier
            .wrapContentSize()
            .background(Color.Red)
            .clickable {
                Log.d("MiTexto2", "Texto clickeado: $txt")
            },
        text = txt,
        color = Color.Blue,
        fontSize = 30.sp,
        fontWeight = FontWeight.Bold
    )
}
@Composable
fun MiTexto3(txt: String) {
    Text(
        modifier = Modifier
            .wrapContentSize()
            .background(Color.Black)
            .clickable {
                Log.d("MiTexto3", "Texto clickeado: $txt")
            },
        text = txt,
        color = Color.Green,
        fontSize = 20.sp,
        fontWeight = FontWeight.Bold
    )
}

@Preview
@Composable
fun MiPreview() {
    Column(modifier = Modifier
        .fillMaxSize()
        .padding(top = 50.dp)) {
        MiTexto("Hola Mundo")
        MiTexto2("Hola viernes")
        MiTexto3("Hola Sabado")
        BloqueTexto("Hola Lunes", "Hola Martes", "Hola Miercoles")
    }
}
@Composable
fun BloqueTexto(txt1: String, txt2: String, txt3: String) {
    Column {
        MiTexto(txt1)

    }
    Row (horizontalArrangement = Arrangement.spacedBy(10.dp)){
        MiTexto2(txt2)
        MiTexto3(txt3)
    }
}


