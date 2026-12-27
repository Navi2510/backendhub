public class BuilderDemo {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder("Aditya");
        sb.append(" Tandon");
        System.out.println(sb);
        sb.insert(2, "O");
        System.out.println(sb);
        sb.delete(0, 2);
        System.out.println(sb);
        sb.reverse();
        System.out.println(sb);

        String s = sb.toString();
        System.out.println(s.length());
    }
}
