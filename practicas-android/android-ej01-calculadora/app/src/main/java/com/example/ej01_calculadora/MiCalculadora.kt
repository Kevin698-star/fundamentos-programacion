package com.example.ej01_calculadora

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.FloatingActionButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.livedata.observeAsState
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

val ListaBotones = listOf(
    "AC", "C", "%", "/",
    "7", "8", "9", "*",
    "4", "5", "6", "+",
    "1", "2", "3", "-",
    "00", "0", ".", "="
)


@Composable
fun MiCalculadora(modifier: Modifier = Modifier, viewModel: OperacionesCalculadora ) {
    val txtOperacion = viewModel.txtOperacion.observeAsState()
    val txtRta = viewModel.txtRta.observeAsState()

    Box(modifier = modifier.fillMaxSize()) {
        Column(
            modifier = modifier.fillMaxSize(),
            horizontalAlignment = Alignment.End
        ) {
            Text(
                text = txtOperacion.value ?: "",
                style = TextStyle(
                    fontSize = 30.sp,
                    textAlign = TextAlign.End
                ),
                maxLines = 5,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.fillMaxWidth()
            )
            Text(
                text = txtRta.value ?: "",
                style = TextStyle(
                    fontSize = 60.sp,
                    textAlign = TextAlign.End
                ),
                maxLines = 2,
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(modifier = Modifier.height(10.dp))

            LazyVerticalGrid(columns = GridCells.Fixed(4)) {
                items(ListaBotones) {
                    Miboton(btn = it, onClick = { viewModel.onButtonClick(it) })
                }
            }
        }
    }
}

@Composable
fun Miboton(btn: String, onClick: () -> Unit) {
    Box(modifier = Modifier.padding(8.dp)) {
        FloatingActionButton(
            onClick = onClick,
            modifier = Modifier.size(80.dp),
            shape = CircleShape,
            contentColor = Color.White,
            containerColor = DefineColor(btn)
        ) {
            Text(
                text = btn,
                fontWeight = FontWeight.Bold,
                fontSize = 30.sp
            )
        }
    }
}

fun DefineColor(btn: String): Color {
    if (btn == "C" || btn == "AC")
        return Color.Red
    if (btn == "%" || btn == "/" || btn == "*" || btn == "+" || btn == "-")
        return Color(0xFFFFA500)
    if (btn == "=")
        return Color.Green

    return Color.LightGray
}