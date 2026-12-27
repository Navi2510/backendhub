public class CapacityDemo {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder();
        System.out.println(sb.length() + " " + sb.capacity());
        sb.append("1234567890123456");               // 16 characters
        System.out.println(sb.length() + " " + sb.capacity());
        sb.append("7");                              // one more
        System.out.println(sb.length() + " " + sb.capacity());
        sb.trimToSize();
        System.out.println(sb.length() + " " + sb.capacity());
    }
}
