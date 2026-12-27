public class DynamicArray {
    private int[] arr = new int[2];          // a normal array inside
    private int size = 0;                    // how many are used

    void add(int el) {
        if (size == arr.length) {            // full: move to a bigger one
            int[] bigger = new int[arr.length * 2];
            for (int i = 0; i < size; i++) bigger[i] = arr[i];
            arr = bigger;
        }
        arr[size++] = el;
    }
    int get(int index) {
        if (index < 0 || index >= size) throw new IndexOutOfBoundsException();
        return arr[index];
    }

    public static void main(String[] args) {
        DynamicArray d = new DynamicArray();
        for (int x : new int[]{4, 10, 13, 15, 17}) {
            d.add(x);
            System.out.println("size " + d.size + ", array length " + d.arr.length);
        }
        System.out.println(d.get(4));
    }
}
