public class Conversions {
    public static void main(String[] args) {
        // implicit: byte to int, char to int
        byte b = 24;
        int i = b;
        char c = 'a';
        int code = c;
        System.out.println(i + " " + code);

        // explicit: int to byte
        int big = 300;
        byte small = (byte) big;
        System.out.println(small + " " + (300 % 256));

        // truncating: float to int
        float f = 15.678f;
        int whole = (int) f;
        System.out.println(whole);
    }
}
