@ExtendWith(MockitoExtension.class)
class ProductServiceTest {
    @Mock ProductRepository productRepository;          // a double, no database
    @InjectMocks ProductService productService;         // the real one, with the double inside

    @Test
    void shouldReturnProductWhenProductExists() {
        when(productRepository.findById(1L)).thenReturn(Optional.of(new Product(1L, "Laptop", 50000, 10)));

        Product result = productService.getProductById(1L);

        assertEquals("Laptop", result.getName());
        verify(productRepository).findById(1L);
    }

    @Test
    void shouldThrowWhenProductDoesNotExist() {
        when(productRepository.findById(99L)).thenReturn(Optional.empty());

        assertThrows(RuntimeException.class, () -> productService.getProductById(99L));
    }

    @Test
    void shouldRejectProductWhenNameExists() {
        Product request = new Product(null, "Keyboard", 200, 5);
        when(productRepository.existsByName("Keyboard")).thenReturn(true);

        assertThrows(IllegalArgumentException.class, () -> productService.createProduct(request));
        verify(productRepository, never()).save(any(Product.class));       // must NOT be stored
    }
}
