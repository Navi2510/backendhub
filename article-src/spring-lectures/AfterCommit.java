// a sketch: the drawing shows LocalEvent, EventListener, AFTER_COMMIT and Kafka
@Service
public class RouteService {
    // routeRepository, ApplicationEventPublisher events, constructor
    @Transactional
    public void update(Route route) {
        routeRepository.save(route);
        events.publishEvent(new RouteChanged(route.getOrganizationId(), route.getRouteId()));   // inside the application
    }
}

@Component
public class RouteChangedListener {
    // KafkaTemplate<String, RouteChanged> kafka, constructor
    @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
    public void send(RouteChanged event) {
        kafka.send("gateway-configuration-events", event);                                      // now to the outside
    }
}

// in the gateway
@KafkaListener(topics = "gateway-configuration-events")
public void onRouteChanged(RouteChanged event) {
    routeRegistry.reload();              // fetches GET /api/gateway/routes again
}
