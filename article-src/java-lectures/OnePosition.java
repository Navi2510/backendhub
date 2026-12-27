public class OnePosition {
    int[] arr = {10, 20, 30};
    int pos = 0;                             // the position is in the list itself

    boolean hasNext() { return pos < arr.length; }
    int next() { return arr[pos++]; }

    public static void main(String[] args) {
        OnePosition l = new OnePosition();
        while (l.hasNext()) {
            int a = l.next();
            while (l.hasNext()) {
                int b = l.next();
                System.out.println(a + " " + b);
            }
        }
    }
}
