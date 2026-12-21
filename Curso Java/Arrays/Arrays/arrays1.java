package Arrays;
import javax.swing.JOptionPane;

public class arrays1 {
    public static void main(String[] args) {
        int nnombres;
        nnombres=Integer.parseInt(JOptionPane.showInputDialog("Ingrese el numero de alumnos"));
        String[] alumnos = new String [nnombres];
    
        for(int i =0; i<nnombres;i++){
            alumnos[i]=JOptionPane.showInputDialog("Ingrese el nombre del alumno " +(i+1));
        }
        String mensaje = "Alumno ingresado: ";
        for(int i =0;i<nnombres;i++){
            mensaje +="\n" + (i+1)+"."+ alumnos[i]+"\n";
        }
        JOptionPane.showMessageDialog(null,mensaje);
    }
    
}
