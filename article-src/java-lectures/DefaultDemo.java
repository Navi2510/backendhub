public class DefaultDemo {
    public static void main(String[] args) {
        Vehicle v = new Car();
        v.drive();
        Vehicle.brake();
    }
}

interface Vehicle {
    default void drive() {                   // Java 8
        System.out.println("Vehicle is driving");
        accelerate();
    }
    static void brake() {                    // Java 8
        System.out.println("Vehicle is braking");
    }
    private void accelerate() {              // Java 9
        System.out.println("Vehicle is accelerating");
    }
}

class Car implements Vehicle { }             // nothing to write
