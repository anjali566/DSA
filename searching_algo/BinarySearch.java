import java.util.Scanner;

public class BinarySearch{
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int[] arr = {23, 45,67, 89, 99, 102};
        System.out.println("Enter a number to be searched");
        int target = sc.nextInt();
        
        int low = 0;
        int high = arr.length - 1;

        int index = -1;
        while(low <= high){
            int mid = low + high / 2;
            if (arr[mid] == target){
                index = mid;
            }
            else if (arr[mid] < target){
                low = mid + 1;
            }
            else{
                high  = mid -1;
            }

        }
        System.out.println(index);
        sc.close();
    }
}