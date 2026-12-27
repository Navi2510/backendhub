@Component
@ConfigurationProperties(prefix = "payment")       // all keys that begin with payment.
public class PaymentProperties {
    private String type;
    private int retryCount;
    private boolean enabled;
    private int timeout;

    public String getType()               { return type; }
    public void setType(String type)      { this.type = type; }
    public int getRetryCount()            { return retryCount; }
    public void setRetryCount(int count)  { this.retryCount = count; }
    public boolean isEnabled()            { return enabled; }
    public void setEnabled(boolean on)    { this.enabled = on; }
    public int getTimeout()               { return timeout; }
    public void setTimeout(int timeout)   { this.timeout = timeout; }
}

@Component
public class PaymentGateway {
    private final PaymentProperties properties;

    public PaymentGateway(PaymentProperties properties) { this.properties = properties; }

    public void print() {
        System.out.println(properties.getType() + " " + properties.getRetryCount() + " "
                + properties.isEnabled() + " " + properties.getTimeout());
    }
}
