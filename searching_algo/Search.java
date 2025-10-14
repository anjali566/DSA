import java.util.Scanner;

public class Search{
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int[] arr = {2, 3, 1, 67, 34, 22};
        System.out.println("Enter a number to be searched : ");
        int num = sc.nextInt();
        
        int index = -1;
        for (int i = 0; i < arr.length; i++){
            if (num == arr[i]){
                index = i;;
                break;
            }
        } 
        if (index > -1){
            System.out.println("Number is at index: " + index);
        }
        else{
            System.out.println("Number you are searching for is not there in the list!!");
        }

        sc.close();
    }
}