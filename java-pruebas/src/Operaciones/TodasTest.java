package Operaciones;

import static org.junit.jupiter.api.Assertions.*; 
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.Test;
import java.time.Duration; 

public class TodasTest {

    private static Todas op;

    @BeforeAll
    public static void setUpOnce() {
        System.out.println("Este se ejecuta una sola vez antes de todas las pruebas");
        op = new Todas();
    }

    @AfterAll
    public static void tearDownOnce() {
        System.out.println("Este se ejecuta una sola vez despues de todas las pruebas");
    }

    @Test
    public void testSuma() {
        assertEquals(8, op.suma(5, 3));
    }

    @Test
    public void testResta() {
        assertEquals(6, op.resta(10, 4));
    }

    @Test
    public void testMultiplicacion() {
        assertEquals(42, op.multiplicacion(6, 7));
    }

    @Test
    public void testDivision() {
        assertEquals(3.0, op.division(9, 3));
    }
    
    @Test
    public void testFallaMultiplicacion() {
        System.out.println("Este test está diseñado para fallar");
        assertEquals(50, op.multiplicacion(5, 5)); // Este test fallará porque 5*5=25, no 50
    }

    @Test
    public void testDivisionPorCero() {
        assertThrows(ArithmeticException.class, () -> {
            op.division(5, 0);
        });
    }
    @Test
    public void testSumaDeNumerosParesEsPar() {
        System.out.println("testSumaDeNumerosParesEsPar con assertTrue");
        assertTrue((op.suma(4, 6) % 2) == 0, "La suma de dos números pares siempre debería ser par.");
    }
    @Test
    public void testMultiplicacionImparNoEsCero() {
        System.out.println("testMultiplicacionImparNoEsCero con assertFalse");
        assertFalse(op.multiplicacion(5, 3) == 0, "La multiplicación de 5 por 3 no debería ser cero.");
    }
    @Test
    public void testObjetoOperacionesExisteDespuesDeConfiguracion() {
        System.out.println("testObjetoOperacionesExisteDespuesDeConfiguracion con assertNotNull");
        assertNotNull(op, "La instancia 'op' debería ser válida (no nula) en todos los tests.");
    }
    @Test
    public void testValorAuxiliarEsNulo() {
        System.out.println("testValorAuxiliarEsNulo con assertNull");
        String valorTemporal = null;
        assertNull(valorTemporal, "El valor temporal debería ser nulo.");
    }
    @Test
    public void testLasReferenciasSonDelMismoObjeto() {
        System.out.println("testLasReferenciasSonDelMismoObjeto con assertSame");
        Todas referenciaAlMismoOp = op; 
        assertSame(op, referenciaAlMismoOp, "Ambas variables deberían referenciar la misma instancia de 'Todas'.");
    }
    @Test
    public void testLasReferenciasSonDeDiferentesObjetos() {
        System.out.println("testLasReferenciasSonDeDiferentesObjetos con assertNotSame");
        Todas nuevaInstanciaDistinta = new Todas(); 
        assertNotSame(op, nuevaInstanciaDistinta, "Las referencias 'op' y 'nuevaInstanciaDistinta' deben ser objetos diferentes.");
    }

    @Test
    public void testRestaNoLanzaExcepcion() {
        System.out.println("testRestaNoLanzaExcepcion con assertDoesNotThrow");
        assertDoesNotThrow(() -> op.resta(5000, 1000), "La resta de números enteros no debería lanzar una excepción.");
    }
    @Test
    public void testDivisionNoExcedeTiempoLimite() {
        System.out.println("testDivisionNoExcedeTiempoLimite con assertTimeout");
        assertTimeout(Duration.ofMillis(20), () -> {
            op.division(1000000, 2);
        }, "La división debería completarse en menos de 20 ms.");
    }
    @Test
    public void testMultiplicacionNoExcedeTiempoLimitePreemptivo() {
        System.out.println("testMultiplicacionNoExcedeTiempoLimitePreemptivo con assertTimeoutPreemptively");
        assertTimeoutPreemptively(Duration.ofMillis(20), () -> {
            op.multiplicacion(98765, 54321);
        }, "La multiplicación debería completarse rápidamente sin exceder el límite.");
    }
    @Test
    public void testDivisionConRestoDecimalConPrecision() {
        System.out.println("testDivisionConRestoDecimalConPrecision con assertEquals y delta");
        assertEquals(0.333333, op.division(1, 3), 0.000001, "1 dividido por 3 debería ser aproximadamente 0.333333.");
    }
}