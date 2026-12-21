package Arrays;

import java.util.Scanner;

public class ejercicio2 {
    public static void main(String[] args) {
        Scanner entrada = new Scanner(System.in);
        float [] numeros = new float[5];
        float sumapositiva=0,sumanegativa=0, mediapositiva, medianegativa;
        int conteopositivo=0, conteonegativo=0, numceros=0; 

        System.out.println("Guardemos numero en el array");

        for(int i=0;i<5;i++){
            System.out.println("Digite un numero");
            numeros[i]= entrada.nextFloat();

            if(numeros[i]==0){
                numceros++;
            }
            else if (numeros[i]>0){
                sumapositiva+=numeros[i];
                conteopositivo++;
            }
            else{
                sumanegativa+=numeros[i];
                conteonegativo++; 
            }
        }
        if(conteopositivo==0){
            System.out.println("No se puede generar la media");
        }else{
            mediapositiva=sumapositiva/conteopositivo;
            System.out.println("La media de los numeros positivos es "+mediapositiva);
        }
        if(conteonegativo==0){
            System.out.println("No se puede generar la media");
        }else{
           medianegativa=sumanegativa/conteonegativo;
           System.out.println("La media de los numeros negativos es "+medianegativa);
        }
        System.out.println("la cantidad de ceros es "+numceros);
    }
    
}
