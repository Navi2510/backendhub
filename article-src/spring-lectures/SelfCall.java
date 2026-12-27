public class SelfCall {
    static class ReportService {
        public void createAll() { System.out.println("createAll"); createOne(); }   // this.createOne()
        public void createOne() { System.out.println("createOne"); }
    }

    static class Proxy extends ReportService {                  // roughly what Spring does
        private final ReportService target = new ReportService();
        @Override public void createAll() { System.out.print("[advice] "); target.createAll(); }
        @Override public void createOne() { System.out.print("[advice] "); target.createOne(); }
    }

    public static void main(String[] args) {
        ReportService service = new Proxy();
        service.createOne();
        System.out.println("---");
        service.createAll();
    }
}
