public class Poly {
    public static void main(String[] args) {
        Human h = new Human();
        h.run();                         // compile time: overloading
        h.run(true);

        Animal a;                        // run time: overriding
        a = new Dog();
        a.run();
        a = new Duck();
        a.run();
    }
}

abstract class Animal {
    abstract void run();
}

class Dog extends Animal {
    void run() { System.out.println("Dog runs on four legs"); }
}

class Duck extends Animal {
    void run() { System.out.println("Duck runs on two legs"); }
}

class Human extends Animal {
    void run() { System.out.println("Human runs at 2 km/h"); }
    void run(boolean dogBehind) {
        System.out.println(dogBehind ? "Human runs at 5 km/h" : "Human runs at 2 km/h");
    }
}
