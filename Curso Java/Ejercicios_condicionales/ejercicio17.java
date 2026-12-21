package Ejercicios_condicionales;
import javax.swing.JOptionPane;

public class ejercicio17 {
    public static void main(String[] args) {
        int codigo, litros, litrosart1=0,conteo600mas=0;
        float preciolitro1=0.6f,importefactura=0,facturatotal=0,preciolitro2=3f,preciolitro3=1.25f;

        for(int i=1;i<=3;i++){
            codigo=Integer.parseInt(JOptionPane.showInputDialog("Articulo "+i+"\nDigite el codigo"));
            litros=Integer.parseInt(JOptionPane.showInputDialog("Articulo "+i+"\nDigite los litros"));
                     
           
            if(codigo==1){
                importefactura=(float)litros*preciolitro1;
                litrosart1+=litros;
            }
            if (codigo==2){
                importefactura=(float)litros*preciolitro2;
            }

            if (codigo==3){
                importefactura=(float)litros*preciolitro3;
            }
            if(importefactura>600){
                conteo600mas++;
            }
            facturatotal+=importefactura;
        }
        System.out.println("Resumen de ventas");
        System.out.println("Facturacion total: " +facturatotal);
        System.out.println("Cantidad de litros vendidos art 1: "+litrosart1);
        System.out.println("Facturas mayores de 600: "+conteo600mas);

    }
    
}
