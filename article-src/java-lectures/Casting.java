public class Casting {
    public static void main(String[] args) {
        String s = "Hello";
        Object obj = s;                      // upcasting, no cast needed
        String back = (String) obj;          // downcasting, you must say it
        System.out.println(back);

        Object number = 10;                  // an Integer is inside
        String wrong = (String) number;      // compiles, fails when it runs
    }
}
