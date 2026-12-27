public class EnumBasic {
    public static void main(String[] args) {
        PaymentStatus status = PaymentStatus.SUCCESS;
        System.out.println(status);

        if (status == PaymentStatus.SUCCESS) {
            System.out.println("Send the receipt");
        }
        // status = 100;            // error: an int is not a PaymentStatus
        // status = Role.ADMIN;     // error: another enum
    }
}

enum PaymentStatus {
    SUCCESS, FAILED, PENDING
}
