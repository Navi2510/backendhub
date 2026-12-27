package com.example.demo;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController                          // this class has endpoints
public class HelloController {

    @GetMapping("/hello")                // GET /hello runs this method
    public String hello() {
        return "Hello World";
    }

    @GetMapping("/bye")
    public String greetBye() {           // the name of the method does not matter
        return "Bye";
    }
}
