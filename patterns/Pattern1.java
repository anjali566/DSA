public class Pattern1 {
    public static void main(String[] args){
        pattern_31(4);
    }
    static void pattern_1(int n){
        for (int row = 1; row<=n; row++){
            for (int column = 1; column <= row; column++){
                System.out.print("* ");
            }
            System.out.println();
        }
    }

    static void pattern_2(int n){
        for (int row = 1; row<=n; row++){
            for (int column = 1; column <=n; column++){
                System.out.print("* ");
            }
            System.out.println();
        }
    }

    static void pattern_3(int n){
        for (int row = 1; row<=n; row++){
            for (int column = 1; column <= n-row+1; column++){
                System.out.print("* ");
            }
            System.out.println();
        }
    }

    static void pattern_4(int n){
        for (int row = 1; row<=n; row++){
            for (int column = 1; column <=row; column++){
                System.out.print(column + " ");
            }
            System.out.println();
        }
    }

    static void pattern_5(int n){
        for (int row = 1; row<=2*n-1; row++){
                int numberOfColumn = row > n? 2*n - row:row;
                for (int column = 1; column <=numberOfColumn; column++){
                    System.out.print("* ");
                }
                System.out.println();
            }
    }

    static void pattern_28(int n){
        for (int row = 1; row<=2*n-1; row++){
                int numberOfColumns = row > n? 2*n - row:row;
                int numberOfSpaces = n - numberOfColumns;
                for (int spaces = 1; spaces <= numberOfSpaces; spaces++){
                    System.out.print(" ");
                }
                for (int column = 1; column <=numberOfColumns; column++){
                    System.out.print("* ");
                }
                System.out.println();
            }
    }

    static void pattern_30(int n){
        for (int row = 1; row <= n; row++){
                int numberOfSpaces = n - row;
                for (int spaces = 1; spaces <= numberOfSpaces; spaces++){
                    System.out.print("  ");
                }
                for (int column = row; column >= 1; column--){
                    System.out.print(column + " ");
                }
                for (int column = 2; column <= row; column++){
                    System.out.print(column + " ");
                }
                System.out.println();
            }
    }

    static void pattern_17(int n){
        for (int row = 1; row <= 2*n -1; row++){
                int columnStart = row > n ? 2*n-row:row;
                int numberOfSpaces = n - columnStart;
                for (int spaces = 1; spaces <= numberOfSpaces; spaces++){
                    System.out.print("  ");
                } 
                for (int column = columnStart; column >= 1; column--){
                    System.out.print(column + " ");
                }
                for (int column = 2; column <= columnStart; column++){
                    System.out.print(column + " ");
                }
                System.out.println();
            }
    }

    static void pattern_31(int n){
        int originalN = n;
        n = 2 * n - 1;
        for (int row = 0; row < n; row++){
            for (int column = 0; column < n; column++){
                int top = row;
                int bottom = n - 1 - row;
                int right = column;
                int left = n - 1 - column;
                int valueAtIndex = originalN - Math.min(Math.min(top, bottom), Math.min(right, left));
                System.out.print(valueAtIndex + " ");
            }
            System.out.println();
        }
    }
}