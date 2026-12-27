public class PoolDemo {
    public static void main(String[] args) {
        String s1 = "Hello";
        String s2 = "Hello";
        System.out.println(s1 == s2);           // same object in the pool

        String s3 = new String("Hello");
        String s4 = new String("Hello");
        System.out.println(s3 == s4);           // two objects in the heap
        System.out.println(s1 == s3);           // pool and heap
        System.out.println(s1.equals(s3));      // same letters
    }
}
