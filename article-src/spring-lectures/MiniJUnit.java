import java.lang.annotation.*;
import java.lang.reflect.*;

public class MiniJUnit {
    @Retention(RetentionPolicy.RUNTIME) @interface Test { }

    static class PriceCalculator {
        double calculatePrice(double price, double discount) {
            if (price < 0) throw new IllegalArgumentException("price must not be negative");
            if (discount < 0 || discount > 100) throw new IllegalArgumentException("discount must be 0 to 100");
            return price - price * discount / 100;
        }
    }

    public static class PriceCalculatorTest {
        PriceCalculator calculator = new PriceCalculator();

        @Test public void shouldApplyDiscount() { assertEquals(800.0, calculator.calculatePrice(1000, 20)); }
        @Test public void shouldKeepPriceWithoutDiscount() { assertEquals(1000.0, calculator.calculatePrice(1000, 0)); }
        @Test public void wrongExpectation() { assertEquals(700.0, calculator.calculatePrice(1000, 20)); }
    }

    static void assertEquals(Object expected, Object actual) {
        if (!expected.equals(actual)) throw new AssertionError("expected: " + expected + " but was: " + actual);
    }

    public static void main(String[] args) throws Exception {
        for (String name : new String[]{"shouldApplyDiscount", "shouldKeepPriceWithoutDiscount", "wrongExpectation"}) {
            Method m = PriceCalculatorTest.class.getMethod(name);
            if (!m.isAnnotationPresent(Test.class)) continue;
            try { m.invoke(new PriceCalculatorTest()); System.out.println("green  " + name); }      // a new object each time
            catch (InvocationTargetException e) { System.out.println("RED    " + name + ": " + e.getCause().getMessage()); }
        }
    }
}
