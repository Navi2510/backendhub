import java.util.*;

public class SortThreeWays {
    public static void main(String[] args) {
        List<Pupil> list = new ArrayList<>(List.of(new Pupil("Rohit", 102, 89),
                new Pupil("Aditya", 101, 85), new Pupil("Sonu", 104, 98), new Pupil("Rohan", 103, 93)));

        Collections.sort(list, new SortByName());
        System.out.println("name:  " + list);
        Collections.sort(list, new SortByMarks());
        System.out.println("marks: " + list);
        Collections.sort(list, new Comparator<Pupil>() {         // anonymous class
            public int compare(Pupil a, Pupil b) { return a.rollNo - b.rollNo; }
        });
        System.out.println("roll:  " + list);
    }
}

class Pupil {
    String name;
    int rollNo, marks;
    Pupil(String name, int rollNo, int marks) { this.name = name; this.rollNo = rollNo; this.marks = marks; }
    public String toString() { return name + " " + rollNo + " " + marks; }
}

class SortByName implements Comparator<Pupil> {
    public int compare(Pupil a, Pupil b) { return a.name.compareTo(b.name); }
}
class SortByMarks implements Comparator<Pupil> {
    public int compare(Pupil a, Pupil b) { return a.marks - b.marks; }
}
