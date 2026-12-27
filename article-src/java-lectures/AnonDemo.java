public class AnonDemo {
    public static void main(String[] args) {
        Person p1 = new Person();
        p1.introduce();

        Person p2 = new Person() {
            String name = "Aditya";

            void greet() {
                System.out.print("Hello! ");
            }
            @Override
            void introduce() {
                greet();
                System.out.println("I am a guest, " + name);
            }
        };
        p2.introduce();
    }
}

class Person {
    void introduce() {
        System.out.println("I am a person");
    }
}
