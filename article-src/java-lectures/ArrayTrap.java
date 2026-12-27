public class ArrayTrap {
    public static void main(String[] args) {
        Dog[] dogs = new Dog[3];
        Animal[] animals = dogs;             // allowed for arrays
        animals[0] = new Dog();              // fine
        animals[1] = new Animal();           // compiles, fails when it runs
    }
}

class Animal { }
class Dog extends Animal { }
