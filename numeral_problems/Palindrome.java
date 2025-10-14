import java.util.Scanner;

public class Palindrome{
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter a number: ");
        int num = sc.nextInt();

        int temp_num = num;
        int rev_num = 0;
        while(temp_num > 0){
            int rem = temp_num % 10;
            rev_num = rev_num * 10 + rem;
            temp_num = temp_num / 10;
        }
        System.out.println("Original number = "+ num);
        System.out.println("reversed number = "+ rev_num);
        if(num == rev_num){
            System.out.println("Palindrome");
        }
        else{
            System.out.println("Not Palindrome");
        }

        sc.close();
         
    }
}