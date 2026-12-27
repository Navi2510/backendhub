public class BoundedBox {
    public static void main(String[] args) {
        NumberBox<Integer> b = new NumberBox<>(5);
        System.out.println(b.twice());
        System.out.println(new NumberBox<>(2.5).twice());
        // NumberBox<String> s;     // error: String is not a Number
    }
}

class NumberBox<T extends Number> {
    private final T value;

    NumberBox(T value) { this.value = value; }

    double twice() {
        return value.doubleValue() * 2;      // allowed: T is surely a Number
    }
}
