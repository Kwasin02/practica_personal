package Ejercicios_condicionales;
import javax.swing.JOptionPane;

public class ejercicio15 {
    public static void main(String[] args) {
        float estatura=0, mediaalt=0, mediaedad=0;
        int edad,contadoraltura=0, contadoredad=0;

        for(int i=0; i<5;i++){
            estatura=Float.parseFloat(JOptionPane.showInputDialog("Ingrese la Altura"));
            mediaalt+=estatura/5;
            if(estatura>1.75){
                contadoraltura++;
            }
        }
        for(int i=0;i<5;i++){
            edad=Integer.parseInt(JOptionPane.showInputDialog("Ingrese la edad"));
            mediaedad+=edad/5;
            if(edad>18){
                contadoredad++;
            }

        }
        System.out.println("Entre los 5 hay "+contadoraltura+ " mas altos de 1.75\nTambien hay "+contadoredad+" Mayores de 18\nLa media de la altura es: "+mediaalt+"\nLa media de la edad es "+mediaedad );

    }

}
