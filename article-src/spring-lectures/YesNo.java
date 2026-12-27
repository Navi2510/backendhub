@Converter
public class BooleanToYesNoConverter implements AttributeConverter<Boolean, String> {
    public String convertToDatabaseColumn(Boolean value) {             // Java -> table
        return value == null ? null : value ? "Y" : "N";
    }
    public Boolean convertToEntityAttribute(String value) {            // table -> Java
        return value == null ? null : "Y".equals(value);
    }
}

// in the entity
@Convert(converter = BooleanToYesNoConverter.class)
private Boolean monitor;
