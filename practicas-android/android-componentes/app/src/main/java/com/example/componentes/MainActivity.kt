package com.example.componentes
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.CutCornerShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.material3.TextField
import androidx.compose.material3.TextFieldDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.font.FontWeight.Companion.Bold
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.componentes.ui.theme.ComponentesTheme
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Call
import androidx.compose.material.icons.filled.Lock
import androidx.compose.material3.*
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.compose.ui.text.input.*
import androidx.compose.ui.res.painterResource


class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ComponentesTheme {
                MisComponentes()
            }
        }
    }
}

@Preview
@Composable
fun MisComponentes() {
    Box(
        modifier = Modifier
            .padding(20.dp)
            .fillMaxSize(),
        contentAlignment = Alignment.Center
    ) {

        Column {
        /*
            MiTextField01("Estilo 01")
            Spacer(modifier = Modifier.height(16.dp))
            MiTextField02("Estilo 02")
            Spacer(modifier = Modifier.height(16.dp))
            MiTextField03("Estilo 03")
            Spacer(modifier = Modifier.height(16.dp))
            MiTextField04("Estilo 04")
            Spacer(modifier = Modifier.height(16.dp))
            MiTextField05("Estilo 05")
            MiButton01("Boton Estilo 01")
            MiButton02("Boton Estilo 02")
            MiButton03("Boton Estilo 03")
            MiButton04("Boton Estilo 04")
            MiButton05("Boton Estilo 05")
            MiButton06("Boton Estilo 06")
            */
            AreaTriangulo()
        }
    }
}
@Composable
fun AreaTriangulo() {
    var base by remember { mutableStateOf("") }
    var altura by remember { mutableStateOf("") }
    var resultado by remember { mutableStateOf("") }

    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        TextField(
            value = base,
            onValueChange = { base = it },
            label = { Text("Base") },
            singleLine = true,
            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number)
        )

        Spacer(modifier = Modifier.height(12.dp))

        TextField(
            value = altura,
            onValueChange = { altura = it },
            label = { Text("Altura") },
            singleLine = true,
            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number)
        )

        Spacer(modifier = Modifier.height(16.dp))

        MiButton01("Calcular Área") {
            val b = base.toFloatOrNull()
            val h = altura.toFloatOrNull()
            resultado = if (b != null && h != null) {
                "Área: ${(b * h) / 2}"
            } else {
                "Ingrese valores válidos"
            }
        }

        Spacer(modifier = Modifier.height(16.dp))

        Text(text = resultado, fontWeight = FontWeight.Bold)
    }
}

@Composable
fun MiButton01(msg: String, onClick: () -> Unit = {}) {
    Button(onClick = onClick) {
        Text(text = msg)
    }
}
@Composable
fun MiButton02(msg: String) {
    Button(onClick = {},
        shape = RoundedCornerShape(8.dp)) {
        Text(text = msg)
    }
}
@Composable
fun MiButton03(msg: String) {
    Button(onClick = {},
        shape = RoundedCornerShape(topStart = 10.dp, bottomEnd = 10.dp))
    {
        Text(text = msg)
    }
}
@Composable
fun MiButton04(msg: String) {
    Button(onClick = {},
        shape = CutCornerShape(8.dp)) {
        Text(text = msg)
    }
}
@Composable
fun MiButton05(msg: String) {
    Button(onClick = {},
        modifier = Modifier.size(100.dp),
        shape = CircleShape)
    {
        Icon(imageVector = Icons.Filled.Call, contentDescription = null)
    }
}
@Composable
fun MiButton06(msg: String) {
    Button(onClick = {},
        shape = RoundedCornerShape(10.dp),
        elevation = ButtonDefaults.buttonElevation(
            defaultElevation = 10.dp,
            pressedElevation = 15.dp
        ),
        colors = ButtonDefaults.buttonColors(
            containerColor = Color.Red,
            contentColor = Color.Black
        ),
        border = BorderStroke(1.dp, Color.Blue)
    ) {
        Text(text = msg)
        Icon(imageVector = Icons.Filled.Lock, contentDescription = null)
    }
}

@Composable
fun MiTextField01(msj: String) {
    val estadoTexto = remember { mutableStateOf("") }

    TextField(
        value = estadoTexto.value,
        onValueChange = { estadoTexto.value = it },
        label = { Text(text = msj) }
    )
}

@Composable
fun MiTextField02(msj: String) {
    val estadoTexto = remember { mutableStateOf("") }

    TextField(
        value = estadoTexto.value,
        onValueChange = { estadoTexto.value = it },
        placeholder = { Text(text = msj) }
    )
}

@Composable
fun MiTextField03(msj: String) {
    val estadoTexto = remember { mutableStateOf("") }

    TextField(
        modifier = Modifier.border(width = 4.dp, color = Color.Red),
        colors = TextFieldDefaults.colors(
            focusedContainerColor = Color.Gray,
            unfocusedContainerColor = Color.LightGray,
        ),
        value = estadoTexto.value,
        onValueChange = { estadoTexto.value = it },
        textStyle = TextStyle(
            color = Color.Black, fontSize = 20.sp, fontWeight = FontWeight.Bold
        ),
        label = { Text(text = msj) }
    )
}

@Composable
fun MiTextField04(msg: String) {
    val estadoTexto = remember { mutableStateOf("") }
    TextField(
        modifier = Modifier
            .background(
                color = Color.Gray,
                shape = RoundedCornerShape(22.dp)
            )
            .border(
                width = 5.dp,
                brush = Brush.horizontalGradient(listOf(Color.Blue, Color.Cyan)),
                shape = RoundedCornerShape(22.dp)
            ),
        value = estadoTexto.value,
        onValueChange = { estadoTexto.value = it },
        textStyle = TextStyle(
            color = Color.Black,
            fontSize = 20.sp,
            fontWeight = Bold
        ),
        colors = TextFieldDefaults.colors(
            focusedContainerColor = Color.Transparent,
            unfocusedContainerColor = Color.Transparent,
            disabledContainerColor = Color.Transparent,
            focusedIndicatorColor = Color.Transparent,
            unfocusedIndicatorColor = Color.Transparent,
        ),
        shape = RoundedCornerShape(22.dp),
        placeholder = {
            Text(text = msg)
        }
    )
}
@Composable
fun MiTextField05(msg: String) {
    val estadoTexto = remember { mutableStateOf("") }

    var isPasswordVisible by remember { mutableStateOf(false) }

    TextField(
        value = estadoTexto.value,
        onValueChange = { estadoTexto.value = it },
        leadingIcon = {
            Icon(painter = painterResource(id = R.drawable.ic_key ), contentDescription = null)
        },
        trailingIcon = {
            TextButton(onClick = {isPasswordVisible = !isPasswordVisible}) {
                Text(text =if (isPasswordVisible) "Ocultar" else "Mostrar")
            }
        },
        singleLine = true,
        visualTransformation =if (isPasswordVisible) VisualTransformation.None else PasswordVisualTransformation(),
        keyboardOptions = KeyboardOptions(
            autoCorrect = false,
            keyboardType = KeyboardType.NumberPassword,
            imeAction = ImeAction.Go
        ),
        placeholder = {
            Text(text = msg)
        }
    )
}

