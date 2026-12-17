package com.example.ej01_calculadora
import android.util.Log
import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel
import org.mozilla.javascript.Context
import org.mozilla.javascript.Scriptable
class OperacionesCalculadora : ViewModel() {
    private val _txtOperacion = MutableLiveData("")
    val txtOperacion: LiveData<String> = _txtOperacion
    private val _txtRta = MutableLiveData("0")
    val txtRta: LiveData<String> = _txtRta
    fun onButtonClick(btn: String) {
        Log.i("Click en Boton", btn)
        _txtOperacion.value?.let { currentOperation ->
            if (btn == "AC") {
                _txtOperacion.value = ""
                _txtRta.value = "0"
                return
            }
            if (btn == "C") {
                if (currentOperation.isNotEmpty()) {
                    _txtOperacion.value = currentOperation.substring(0, currentOperation.length - 1)
                    return
                }
            }
            if (btn == "=") {
                _txtOperacion.value = _txtRta.value
                return
            }
            // --- INICIO DE LA MODIFICACIÓN PARA EL ERROR 2: Evitar agrupar signos de operación ---
            val isBtnOperator = isOperator(btn)
            val lastChar = if (currentOperation.isNotEmpty()) currentOperation.last().toString() else ""
            val isLastCharOperator = isOperator(lastChar)
            if (isBtnOperator && isLastCharOperator && currentOperation.isNotEmpty()) {
                _txtOperacion.value = currentOperation.substring(0, currentOperation.length - 1) + btn
            } else {
                _txtOperacion.value = currentOperation + btn
            }
            try{
                _txtRta.value = calcularOperacion(_txtOperacion.value.toString())
            }catch (_: Exception){}
        }
    }
}
fun isOperator(s: String): Boolean {
    return s == "+" || s == "-" || s == "*" || s == "/" || s == "%"
}
fun calcularOperacion(formula: String): String {
    val context: Context = Context.enter()
    context.optimizationLevel = -1
    val scriptable: Scriptable = context.initStandardObjects()
    val rtaFinal= context.evaluateString(scriptable, formula, "javascript", 1, null).toString()
    return rtaFinal
}