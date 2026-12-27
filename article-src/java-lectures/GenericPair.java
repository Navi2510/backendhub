public class GenericPair {
    public static void main(String[] args) {
        Pair<Integer, String> p = new Pair<>(23, "Aditya");
        System.out.println(p.first + ", " + p.second);

        printPair(11, "Hello");              // T = Integer, U = String
        printPair("Hi", true);               // T = String, U = Boolean
    }

    static <T, U> void printPair(T first, U second) {
        System.out.println(first + ", " + second);
    }
}

class Pair<T, U> {
    T first;
    U second;

    Pair(T first, U second) {
        this.first = first;
        this.second = second;
    }
}
