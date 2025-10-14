import java.util.Scanner;

public class Fibonacci{
    public static void main(String[] args) {
         Scanner sc = new Scanner(System.in);
         System.out.println("Enter the value of N: ");
         int n= sc.nextInt();

         int first = 0;
         int next = 1;
         int count = 2;

         while(count <= n){
            System.out.println(next);
            int temp = next;
            next  = first + next; 
            first = temp;
            count++;

         }
         sc.close();
    }
}