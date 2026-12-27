// a sketch in the pattern of the earlier lectures, not the code of the video
@Service
public class RouteService {
    // routeRepository, versionRepository, userRepository, constructor

    @Transactional
    public Route create(CreateRouteRequest request, Authentication authentication) {
        Long organizationId = userRepository.findByUsername(authentication.getName())
                .orElseThrow().getOrganizationId();                 // from the login, NOT from the request

        Route route = routeRepository.save(new Route(organizationId, request));
        versionRepository.save(RouteVersion.created(route));        // history in the same transaction
        return route;
    }
}
