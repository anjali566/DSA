import java.util.Scanner;

public class Calculator{
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        while(true){
            System.out.println("enter the operator: ");
            char operator = sc.next().trim().charAt(0);
            float result = 0;
            if (operator == '+' || operator == '-' || operator == '*' || operator == '/' || operator == '%'){

                System.out.println("enter num_1: ");
                int num_1 = sc.nextInt();
                
                System.out.println("enter num_2: ");
                int num_2 = sc.nextInt();

                if (operator == '+'){
                    result = num_1 + num_2;
                }
                if (operator == '-'){
                    result = num_1 - num_1;
                }
                if (operator == '/'){
                    result = num_1 / num_2;
                }
                if (operator == '*'){
                    result = num_1 * num_2;
                }
                if (operator == '%'){
                    result = num_1 % num_2;
                }
            else if (operator == 'x' || operator == 'X'){
                break;
            }
            else {
                System.out.println("Invalid operator");
            }
        
            System.out.println(result);
            }
            
        }
        
    }
    // sc.close() should be inside the main method, but since the loop is infinite, it will never be reached.
    // If you want to allow exit, you can add a break condition and then call sc.close() before exiting.
}