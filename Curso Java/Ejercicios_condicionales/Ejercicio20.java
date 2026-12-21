package Ejercicios_condicionales;

import javax.swing.JOptionPane;

public class Ejercicio20 {
    public static void main(String[] args) {
        int notas,reprobado=0;
        for(int i =1;i<=5;i++){
            notas=Integer.parseInt(JOptionPane.showInputDialog("Alumno "+i+"\nIngrese su definitiva de 1 a 10"));
            if(notas>6){
                reprobado++;
            }
        }
        JOptionPane.showMessageDialog(null,"Los estudiantes reprobados son: "+ reprobado);
    }
}
