@WebServlet("/users")
public class UserServlet extends HttpServlet {
    private final UserService userService = new UserService();

    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse res) throws IOException {
        String id = req.getParameter("id");                  // always a String
        String name = req.getParameter("name");
        res.setContentType("application/json");

        if (id == null || name == null) {
            res.setStatus(400);
            res.getWriter().write("{\"message\": \"some fields are missing\"}");
            return;
        }
        userService.createUser(new User(Integer.parseInt(id), name));
        res.setStatus(201);
        res.getWriter().write("{\"message\": \"user added\"}");
    }

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse res) throws IOException {
        String id = req.getParameter("id");
        res.setContentType("application/json");

        if (id == null) {                                    // GET /users: all
            res.getWriter().write(usersToJson(userService.getAllUsers()));
            return;                                          // forgotten in the video at first!
        }
        User user = userService.getUserById(Integer.parseInt(id));
        if (user == null) { res.setStatus(404); return; }
        res.getWriter().write(userToJson(user));             // the JSON is put together by hand
    }
}
