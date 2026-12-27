import java.lang.ref.*;

public class RefKinds {
    static class Student { }

    public static void main(String[] args) throws InterruptedException {
        Student strong = new Student();
        WeakReference<Student> weak = new WeakReference<>(new Student());
        SoftReference<Student> soft = new SoftReference<>(new Student());
        PhantomReference<Student> phantom = new PhantomReference<>(strong, new ReferenceQueue<>());

        System.gc();                      // please run now
        Thread.sleep(200);

        System.out.println("strong is there: " + (strong != null));
        System.out.println("soft is there:   " + (soft.get() != null));
        System.out.println("weak is there:   " + (weak.get() != null));
        System.out.println("phantom.get():   " + phantom.get());
    }
}
