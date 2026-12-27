import java.util.*;

public class WildcardSuper {
    public static void main(String[] args) {
        List<Animal> animals = new ArrayList<>();
        List<Object> objects = new ArrayList<>();

        fill(animals);
        fill(objects);
        System.out.println(animals.size() + " " + objects.size());
    }

    static void fill(List<? super Animal> list) {
        list.add(new Animal());              // writing is safe
        list.add(new Dog());
        Object o = list.get(0);              // reading gives only Object
        // Animal a = list.get(0);           // error
    }
}

class Animal { }
class Dog extends Animal { }
