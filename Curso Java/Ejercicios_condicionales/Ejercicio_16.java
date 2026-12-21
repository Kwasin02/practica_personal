/*Ejercicio 16:
 * Pide un numero (que debe estar entre 1 y 10) y mostrar
 * la tabla de multiplicar de dicho numero
 */
package Ejercicios_condicionales;

import javax.swing.JOptionPane;

public class Ejercicio_16 {

	public static void main(String[] args) {
		//variables
		int numero;
		//entrada
		numero = Integer.parseInt(JOptionPane.showInputDialog("Tabla de Multiplicar\nDigite un numero de 1 a 10"));
		//proceso
		for (int i=1;i<=12;i++) { 			         //aumenta i en 1 hasta que i sea menor o igual a 12, 			
			if (numero>=1 && numero<=10){	//si numero es mayor o igual a 1 y ademas numero es menor o igual a 10			 
				System.out.println(numero+" * "+i+" = "+numero*i);		//imprimir
			}
			else {		//de lo contrario imprimir
				System.out.println("Opcion incalida");
				break;	//terminar ciclo
			}
			
		}
		
	}

}