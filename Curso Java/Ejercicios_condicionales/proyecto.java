package Ejercicios_condicionales;
import javax.swing.*;

public class proyecto {
    public static void main(String[] args) {
        int sueldos=0, contador=0, sumasueldo=0;
        for(int i = 0; i<
                10; i++){
            sueldos= Integer.parseInt(JOptionPane.showInputDialog("Ingrese los salarios de sus 10 empleados"));
            sumasueldo+=sueldos;
            if(sueldos>=1000){
                contador++;

            }
        }
        JOptionPane.showMessageDialog(null,"Los salarios mayores a 1000 son: "+contador +
                "\nY el valor total de los salarios es: "+sumasueldo);
    }
}