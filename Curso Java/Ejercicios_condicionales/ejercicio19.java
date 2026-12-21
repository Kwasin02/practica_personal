package Ejercicios_condicionales;

import javax.swing.JOptionPane;

public class ejercicio19 {
    public static void main(String[] args) {
        int salario, salariomax=Integer.MIN_VALUE;
        for(int i=1;i<=3;i++){
            salario=Integer.parseInt(JOptionPane.showInputDialog("Ingrese el salario del trabajador "+i));
            if(salario>salariomax){
                salariomax=salario;
            }
        }
        JOptionPane.showMessageDialog(null,"El salario maximo es: "+salariomax);
    }
    
}