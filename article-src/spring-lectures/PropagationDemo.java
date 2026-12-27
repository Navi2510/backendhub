import java.util.*;

public class PropagationDemo {
    static class Tx { List<String> rows = new ArrayList<>(); boolean rollbackOnly; }
    static List<String> table = new ArrayList<>();
    static Deque<Tx> stack = new ArrayDeque<>();

    static void transactional(boolean requiresNew, Runnable work) {
        boolean create = requiresNew || stack.isEmpty();
        if (create) stack.push(new Tx());                          // the old one waits below
        Tx tx = stack.peek();
        try { work.run(); }
        catch (RuntimeException e) { tx.rollbackOnly = true; throw e; }
        finally {
            if (create) { stack.pop(); if (!tx.rollbackOnly) table.addAll(tx.rows); }
        }
        if (create && tx.rollbackOnly) throw new RuntimeException("UnexpectedRollbackException");
    }

    static void run(String name, boolean auditIsNew, boolean auditFails, boolean orderFails) {
        table.clear();
        String result = "ok";
        try {
            transactional(false, () -> {
                stack.peek().rows.add("order");
                try {
                    transactional(auditIsNew, () -> {
                        stack.peek().rows.add("audit");
                        if (auditFails) throw new RuntimeException("audit failed");
                    });
                } catch (RuntimeException caught) { }              // the order catches it
                if (orderFails) throw new RuntimeException("order failed");
            });
        } catch (RuntimeException e) { result = e.getMessage(); }
        System.out.println(name + ": stored " + table + ", " + result);
    }

    public static void main(String[] args) {
        run("REQUIRED,     order fails", false, false, true);
        run("REQUIRED,     audit fails", false, true, false);
        run("REQUIRES_NEW, order fails", true, false, true);
        run("REQUIRES_NEW, audit fails", true, true, false);
    }
}
