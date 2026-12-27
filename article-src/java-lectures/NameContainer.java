import java.util.*;

public class NameContainer implements Iterable<String> {
    private final String[] names;

    NameContainer(String[] names) { this.names = names; }

    @Override
    public Iterator<String> iterator() {
        return new Iterator<String>() {      // anonymous class
            private int pos = 0;

            @Override
            public boolean hasNext() { return pos < names.length; }

            @Override
            public String next() {
                if (!hasNext()) throw new NoSuchElementException();
                return names[pos++];
            }
        };
    }

    public static void main(String[] args) {
        NameContainer c = new NameContainer(new String[]{"Aditya", "Rohit", "Rohan"});

        Iterator<String> it = c.iterator();
        while (it.hasNext()) System.out.println(it.next());

        for (String name : c) System.out.println(name);
    }
}
