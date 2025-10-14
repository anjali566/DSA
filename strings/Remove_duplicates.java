import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class Remove_duplicates {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter a statement with duplicate words");

        String str = sc.nextLine();
        String[] words = str.toLowerCase().split("\\s+");

        Map<String, Integer> wordCount = new HashMap<>();
        for(String word : words){
            wordCount.put(word, wordCount.getOrDefault(word, 0) + 1);
        }
        String req_string = "";
        for (String word : wordCount.keySet()){
            if (wordCount.get(word) == 1){
                req_string  = req_string + word + " ";
            }
        }
        System.out.println(req_string);

        sc.close();

    }
}