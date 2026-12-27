public class GenericBox {
    public static void main(String[] args) {
        Box<Integer> b1 = new Box<>(10);
        Box<String> b2 = new Box<>("Hello");

        int sum = b1.get() + 5;                      // no cast
        System.out.println(sum);
        System.out.println(b2.get().substring(1));   // string methods work

        // b1.set("Hello");             // error at compile time
        // String s = (String) b1.get();  // error at compile time
    }
}

class Box<T> {
    private T value;

    Box(T value) { this.value = value; }
    T get() { return value; }
    void set(T value) { this.value = value; }
}
