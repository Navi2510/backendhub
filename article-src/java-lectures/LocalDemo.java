public class LocalDemo {
    public static void main(String[] args) {
        Object o = make();                // make() is already over here
        System.out.println(o);            // calls o.toString()
    }

    static Object make() {
        int y = 10;                       // never changed: effectively final

        class Local {
            @Override
            public String toString() {
                return "y is " + y;
            }
        }
        return new Local();
    }
}
