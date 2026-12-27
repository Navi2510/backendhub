import java.util.*;

public class WildcardExtends {
    public static void main(String[] args) {
        List<Animal> animals = new ArrayList<>();
        animals.add(new Animal());

        List<Dog> dogs = new ArrayList<>();
        dogs.add(new Dog());
        dogs.add(new Dog());

        feed(animals);
        feed(dogs);
    }

    static void feed(List<? extends Animal> list) {
        for (Animal a : list) {              // reading is safe
            a.eat();
        }
        // list.add(new Dog());              // error: writing is not allowed
    }
}

class Animal { void eat() { System.out.println("Animal eats"); } }
class Dog extends Animal { void eat() { System.out.println("Dog eats"); } }
