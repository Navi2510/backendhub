public interface NotificationService {
    String send();
}

@Service
@Profile("prod")                                   // this bean exists only in prod
public class NotificationServiceImpl implements NotificationService {
    public String send() { return "Here is your notification"; }        // costs real money
}

@Service
@Profile({"default", "dev", "stage"})              // and this one everywhere else
public class DummyNotificationServiceImpl implements NotificationService {
    public String send() { return "Dummy notification, nothing was sent"; }
}

@RestController
@RequestMapping("/api/notifications")
public class NotificationController {
    private final NotificationService notificationService;             // only the interface

    public NotificationController(NotificationService notificationService) {
        this.notificationService = notificationService;
    }

    @PostMapping
    public ResponseEntity<String> send() { return ResponseEntity.ok(notificationService.send()); }
}
