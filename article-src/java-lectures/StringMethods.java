public class StringMethods {
    public static void main(String[] args) {
        String s = "Aditya";
        System.out.println(s.length());              // 6
        System.out.println(s.charAt(2));             // i
        System.out.println(s.indexOf("ty"));         // 3
        System.out.println(s.contains("dit"));       // true
        System.out.println(s.substring(1, 4));       // dit
        System.out.println(s.toUpperCase());         // ADITYA
        System.out.println(s.replace('i', 'o'));     // Adotya
        System.out.println("ABC".compareTo("ABD"));  // -1
        System.out.println(s);                       // still Aditya
    }
}
