@WebMvcTest(ProductController.class)                // only the web layer
class ProductControllerTest {
    @Autowired MockMvc mockMvc;
    @MockitoBean ProductService productService;     // a double, put into the container

    @Test
    void shouldReturnProduct() throws Exception {
        when(productService.getProductById(1L)).thenReturn(new Product(1L, "Laptop", 50000, 10));

        mockMvc.perform(get("/api/products/1").accept(MediaType.APPLICATION_JSON))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.name").value("Laptop"));
    }

    @Test
    void shouldCreateProduct() throws Exception {
        when(productService.createProduct(any(Product.class))).thenReturn(new Product(10L, "Keyboard", 200, 5));

        mockMvc.perform(post("/api/products")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content("{\"name\":\"Keyboard\",\"price\":200,\"stock\":5}"))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.id").value(10));
    }
}
