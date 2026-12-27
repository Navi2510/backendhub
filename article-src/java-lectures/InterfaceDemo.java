public class InterfaceDemo {
    public static void main(String[] args) {
        Flyable f = new Bird();
        f.fly();
        f = new Aeroplane();
        f.fly();
    }
}

interface Flyable {
    void fly();                          // no body, public on its own
}

class Bird implements Flyable {
    @Override
    public void fly() {
        System.out.println("Bird: flap the wings");
    }
}

class Aeroplane implements Flyable {
    @Override
    public void fly() {
        System.out.println("Aeroplane: use the engines");
    }
}
