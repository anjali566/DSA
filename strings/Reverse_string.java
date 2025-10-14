import java.util.Scanner;

public class Reverse_string {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        System.out.println("Enter a string");
        String str = sc.nextLine();

        String rev_str = "";
        for (int i = str.length() - 1; i >= 0; i--){
            rev_str = rev_str + str.charAt(i);
        }
        System.out.println(rev_str);
        if (str.equals(rev_str)){
            System.out.println("The given string is a palindrome");
        } else {
            System.out.println("The given string is not a palindrome");
        }
        sc.close();
    }
}
