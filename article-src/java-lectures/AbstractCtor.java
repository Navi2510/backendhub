public class AbstractCtor {
    public static void main(String[] args) {
        Animal a = new Dog("Bruno");
        a.makeSound();
        a.sleep();
        Animal.info();
    }
}

abstract class Animal {
    String name;
    static int legs = 4;

    Animal(String name) {                 // allowed
        this.name = name;
    }
    abstract void makeSound();
    final void sleep() {                  // allowed, children cannot change it
        System.out.println(name + " is sleeping");
    }
    static void info() {                  // allowed
        System.out.println("legs: " + legs);
    }
}

class Dog extends Animal {
    Dog(String name) {
        super(name);
    }
    @Override
    void makeSound() {
        System.out.println(name + " barks");
    }
}
