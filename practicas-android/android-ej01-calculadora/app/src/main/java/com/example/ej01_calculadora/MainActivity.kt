package com.example.ej01_calculadora

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Scaffold
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.tooling.preview.Preview
import androidx.lifecycle.ViewModelProvider
import com.example.ej01_calculadora.ui.theme.Ej01_calculadoraTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val opeCal=ViewModelProvider(this).get(OperacionesCalculadora::class.java)
        enableEdgeToEdge()
        setContent {
            Ej01_calculadoraTheme {
                Scaffold(modifier = Modifier.fillMaxSize()){innerPadding ->
                    MiCalculadora(modifier = Modifier.padding(innerPadding), opeCal)
                }
            }
        }
    }
}

