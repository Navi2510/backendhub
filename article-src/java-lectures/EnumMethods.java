public class EnumMethods {
    public static void main(String[] args) {
        for (Direction d : Direction.values()) {
            System.out.println(d.ordinal() + " " + d.name());
        }
        Direction e = Direction.valueOf("EAST");
        System.out.println(e == Direction.EAST);

        Direction x = Direction.valueOf("east");     // wrong case
    }
}

enum Direction { NORTH, SOUTH, EAST, WEST }
