# Logical operators
age = 20
is_registered = True
meets_age_requirement = age >= 17
is_eligible = meets_age_requirement and is_registered
meets_any_requirement = meets_age_requirement or is_registered
not_registered = not is_registered
print("Meets age requirement:", meets_age_requirement)
print("Is registered:", is_registered)
print("Eligible to participate:", is_eligible)
print("Meets at least one requirement:", meets_any_requirement)
print("Not registered:", not_registered)