public class CircularQueue {
    private int[] arr = new int[4];
    private int front = 0, size = 0;

    void offer(int x) {
        if (size == arr.length) grow();
        arr[(front + size) % arr.length] = x;       // the first free place
        size++;
    }
    int poll() {
        if (size == 0) throw new RuntimeException("queue is empty");
        int x = arr[front];
        front = (front + 1) % arr.length;           // after the last comes 0
        size--;
        return x;
    }
    private void grow() {
        int[] bigger = new int[arr.length * 2];
        for (int i = 0; i < size; i++) bigger[i] = arr[(front + i) % arr.length];
        arr = bigger;
        front = 0;
    }

    public static void main(String[] args) {
        CircularQueue q = new CircularQueue();
        for (int x : new int[]{4, 5, 6, 7}) q.offer(x);
        System.out.println(q.poll() + " " + q.poll());
        q.offer(9);                                  // goes to index 0
        q.offer(10);                                 // goes to index 1
        q.offer(11);                                 // full: grows first
        while (q.size > 0) System.out.print(q.poll() + " ");
    }
}
