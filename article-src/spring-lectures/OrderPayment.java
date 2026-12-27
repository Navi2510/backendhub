@Service
public class OrderService {
    // orderRepository, paymentAuditService

    @Transactional                                                   // the outer method
    public void placeOrder(Order order) {
        orderRepository.save(order);
        try {
            paymentAuditService.audit(order);
        } catch (RuntimeException e) {
            log.warn("audit failed", e);
        }
    }
}

@Service
public class PaymentAuditService {
    // paymentAuditRepository

    @Transactional(propagation = Propagation.REQUIRES_NEW)           // the inner one: on its own
    public void audit(Order order) {
        paymentAuditRepository.save(new PaymentAudit(order.getId(), order.getAmount(), true));
    }
}
