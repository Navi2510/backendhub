import java.util.*;

public class MinHeap {
    private final List<Integer> a = new ArrayList<>(List.of(10, 30, 20, 40, 50));

    void offer(int x) {
        a.add(x);                                    // at the end
        int i = a.size() - 1;
        while (i > 0 && a.get(i) < a.get((i - 1) / 2)) {
            Collections.swap(a, i, (i - 1) / 2);     // up
            i = (i - 1) / 2;
        }
    }
    int poll() {
        int top = a.get(0);
        Collections.swap(a, 0, a.size() - 1);
        a.remove(a.size() - 1);
        int i = 0;
        while (2 * i + 1 < a.size()) {
            int child = 2 * i + 1;
            if (child + 1 < a.size() && a.get(child + 1) < a.get(child)) child++;
            if (a.get(i) <= a.get(child)) break;
            Collections.swap(a, i, child);           // down
            i = child;
        }
        return top;
    }

    public static void main(String[] args) {
        MinHeap h = new MinHeap();
        System.out.println("start:    " + h.a);
        h.offer(5);
        System.out.println("offer(5): " + h.a);
        h.offer(8);
        System.out.println("offer(8): " + h.a);
        System.out.println("poll():   " + h.poll() + " " + h.a);
    }
}
