public class AbstractCar {
    public static void main(String[] args) {
        Car c = new ElectricCar();
        c.start();
        c.accelerate();

        c = new FuelCar();
        c.start();
        c.accelerate();
    }
}

abstract class Car {
    void start() {                       // same for every car
        System.out.println("Car started");
    }
    abstract void accelerate();          // each car does it its own way
}

class FuelCar extends Car {
    @Override
    void accelerate() {
        System.out.println("Fuel car: burn more fuel");
    }
}

class ElectricCar extends Car {
    @Override
    void accelerate() {
        System.out.println("Electric car: send more current");
    }
}
