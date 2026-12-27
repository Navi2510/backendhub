public class MyLinkedList {
    private static class Node {
        int data;
        Node next;                           // the next box, or null
        Node(int data) { this.data = data; }
    }

    private Node head, tail;

    void add(int el) {
        Node n = new Node(el);
        if (head == null) head = n;          // the first one
        else tail.next = n;                  // join it to the last one
        tail = n;
    }
    void insert(int index, int el) {
        Node n = new Node(el);
        if (index == 0) {
            n.next = head;
            head = n;
            if (tail == null) tail = n;
            return;
        }
        Node prev = head;
        for (int i = 0; i < index - 1; i++) prev = prev.next;
        n.next = prev.next;
        prev.next = n;
        if (n.next == null) tail = n;
    }
    void print() {
        for (Node n = head; n != null; n = n.next) System.out.print(n.data + " ");
        System.out.println();
    }

    public static void main(String[] args) {
        MyLinkedList list = new MyLinkedList();
        for (int x = 4; x <= 7; x++) list.add(x);
        list.print();
        list.insert(1, 8);
        list.print();
    }
}
