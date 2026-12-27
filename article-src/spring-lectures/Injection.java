public class Injection {
    static String find(String name) {                              // glued together: never do this
        return "SELECT * FROM students WHERE name = '" + name + "'";
    }

    public static void main(String[] args) {
        System.out.println(find("Rohit"));
        System.out.println(find("O'Brien"));
        System.out.println(find("x' OR '1'='1"));
    }
}
