# Aim: To validate that a string contains only
# alphanumeric characters using assert.

def check_alphanumeric(string):
    assert string.isalnum(), \
        "String should contain only alphanumeric characters"

    return "String is valid"


print(check_alphanumeric("Python123"))

# Output:
# String is valid
