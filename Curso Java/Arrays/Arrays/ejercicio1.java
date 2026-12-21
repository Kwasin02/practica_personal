package Arrays;

import java.util.Scanner;

public class ejercicio1 {
    public static void main(String[] args) {
        int numeros ;
        Scanner scanner = new Scanner(System.in);
        int[] numeral = new int[5];
        System.out.println("Guarde los 5 numeros del arreglo");
        for(int i=0;i<5;i++){
            System.out.println("ingrese el numero "+ (i+1));
            numeral[i]=scanner.nextInt();
        }
        for(int i: numeral){
            System.out.println("Los numeros listados son: "+ i);
        }
        for(int i = numeral.length-1;i>0;i--){
            System.out.println(numeral[i]);
        }

       
    }
}


     