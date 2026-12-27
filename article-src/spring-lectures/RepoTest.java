@DataJpaTest                                        // only JPA, with a database in memory
class ProductRepositoryTest {
    @Autowired ProductRepository productRepository;

    @Test
    void shouldFindProductByName() {
        productRepository.save(new Product(null, "Laptop", 50000, 10));

        assertTrue(productRepository.existsByName("Laptop"));
        assertFalse(productRepository.existsByName("Phone"));
    }                                               // rolled back afterwards
}
