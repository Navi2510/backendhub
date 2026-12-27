public class NumberForms {
    public static void main(String[] args) {
        byte b1 = 5;       // decimal
        byte b2 = 0b101;   // binary, starts with 0b
        byte b3 = 05;      // octal, starts with 0
        byte b4 = 0x5;     // hexadecimal, starts with 0x
        System.out.println(b1 + " " + b2 + " " + b3 + " " + b4);

        System.out.println(0xa + " " + 0xf);

        double avogadro = 6.022e23;       // scientific way
        System.out.println(avogadro);

        long big = 12_34_56_789;          // underscores are ignored
        System.out.println(big);
    }
}
