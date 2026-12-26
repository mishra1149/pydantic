"""Pydantic Validators and Computed Fields

1. Field Validator ("@field_validator")
   
   - Used to validate a single field in a Pydantic model.
   - Example: Checking if age is above 18, email is valid, or height is within a specific range.
   - The field must be declared inside the Pydantic model before we can validate it.

2. Model Validator ("@model_validator")
   
   - Used to validate multiple fields together or check conditions between different fields.
   - Example: If a patient's age is above 60, an emergency contact number must be provided.
   - The fields we want to check must be available in the Pydantic model.

3. Computed Field ("@computed_field")
   
   - Used to calculate a new value using existing fields of the model.
   - Example: Calculating BMI using height and weight, or total price using price and quantity.
   - We do not need to declare the computed field as a normal input field inside the Pydantic model. We can create it using "@computed_field" and "@property".
   - However, the fields used in the calculation (like height and weight) must be available in the model.

In Short:

- Field Validator = Validates one field.
- Model Validator = Validates multiple fields together.
- Computed Field = Calculates a new value using existing fields."""