public class EnumFields {
    public static void main(String[] args) {
        Direction d = Direction.SOUTH;
        System.out.println(d + " " + d.getDegree());
        d.move();
    }
}

enum Direction {
    NORTH(0)   { public void move() { System.out.println("y + 1"); } },
    EAST(90)   { public void move() { System.out.println("x + 1"); } },
    SOUTH(180) { public void move() { System.out.println("y - 1"); } },
    WEST(270)  { public void move() { System.out.println("x - 1"); } };

    private final int degree;

    Direction(int degree) {              // private on its own
        this.degree = degree;
    }
    public int getDegree() {
        return degree;
    }
    public abstract void move();         // every constant must write it
}
