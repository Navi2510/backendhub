@Controller                                        // not @RestController!
public class HelloController {

    @GetMapping("/")
    public String showHomePage(Model model) {
        model.addAttribute("message", "Enter your name");
        return "home";                             // the name of a page, not the text "home"
    }

    @PostMapping("/greet")
    public String greetUser(@RequestParam String name, Model model) {
        model.addAttribute("message", "Hello, " + name);
        return "home";
    }
}
