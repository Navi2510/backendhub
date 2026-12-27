import static org.junit.jupiter.api.Assertions.*;

class PriceCalculatorTest {
    private PriceCalculator calculator;

    @BeforeEach
    void setUp() { calculator = new PriceCalculator(); }        // before every single test

    @Test
    void shouldApplyDiscountToPrice() {
        double price = 1000, discount = 20;                             // arrange
        double actual = calculator.calculatePrice(price, discount);     // act
        assertEquals(800, actual);                                      // assert: first expected, then actual
    }

    @Test
    void shouldRejectDiscountAbove100() {
        IllegalArgumentException e = assertThrows(IllegalArgumentException.class,
                () -> calculator.calculatePrice(1000, 120));
        assertEquals("discount must be 0 to 100", e.getMessage());
    }
}
