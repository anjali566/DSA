import java.util.Scanner;

public class MaximumNumber{
    public static void main(String[] args){
        Scanner sc  = new Scanner(System.in);

        System.out.println("Enter 3 numbers : ");
        int a = sc.nextInt();
        int b = sc.nextInt();
        int c = sc.nextInt();

        int max = a;
        if (b > max){
            max = b;
        }
        if (c > max){
            max = c;
        }
        System.out.println("Maximum number = " + max);

        //System.out.println(Math.max(a, Math.max(b, c)));
        sc.close();
    }
}