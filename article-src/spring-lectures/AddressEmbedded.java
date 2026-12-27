@Embeddable                                                // no @Entity, no @Id, no table
public class Address {
    private String houseNumber;
    private String city;
    private String pinCode;
}

@Entity
public class Student {
    // ...
    @Embedded
    @AttributeOverrides({
        @AttributeOverride(name = "houseNumber", column = @Column(name = "current_house_number")),
        @AttributeOverride(name = "city",        column = @Column(name = "current_city")),
        @AttributeOverride(name = "pinCode",     column = @Column(name = "current_pin_code"))
    })
    private Address currentAddress;

    @Embedded
    private Address permanentAddress;                      // keeps the names house_number, city, pin_code

    @ElementCollection                                     // several values: they need their own table
    @CollectionTable(name = "student_skills", joinColumns = @JoinColumn(name = "student_id"))
    @Column(name = "skill")
    private Set<String> skills = new HashSet<>();
}
