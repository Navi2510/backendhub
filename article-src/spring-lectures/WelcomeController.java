@RestController
@RequestMapping("/api/demo")
public class DemoController {
    @Value("${app.welcome.message}")               // the key from the file
    private String message;

    @Value("${app.welcome.users}")                 // "Aditya, Rohit, Sohan" becomes a list
    private List<String> users;

    @GetMapping("/greet")
    public ResponseEntity<String> greet() {
        return ResponseEntity.ok(message + " " + users);
    }
}
