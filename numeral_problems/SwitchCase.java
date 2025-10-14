import java.util.Scanner;

public class SwitchCase{
    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter the fruit name: ");
        String fruit_name = sc.next();

        switch (fruit_name) {
            case "apple":
                System.out.println("Red fruits");
                //break;
            case "orange":
                System.out.println("orange fruits");
                break;
            case "banana":
                System.out.println("yellow fruits");
                break;
            case "grapes":
                System.out.println("green fruits");
                break;
        
            default:
                break;
        }
        sc.close();
        //switch (day){
        //case 1:
        //case 2:
        //case 3:
        //case 4:
        //case 5:
        //    System.out.println("Weekend");
        //case 6:
        //case 7:
        //    System.out.println("Weekend");
//
        //}

        //switch (day) {
        //    case 1, 2, 3, 4, 5 -> System.out.println("Weekend");
        //    case 6, 7 -> System.out.println("Weekend");
        }
    }
}