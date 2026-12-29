
def suggest_fix(bug_type):

    suggestions = {
        "Division by Zero": {
            "cause": "Denominator may be zero.",
            "fix": "Check denominator before division.",
            "example": "if b != 0:\n    result = a / b\nelse:\n    result = None"
        },

        "Indexing Risk": {
            "cause": "Collection may be empty.",
            "fix": "Check collection length before accessing index.",
            "example": "if items:\n    value = items[0]"
        },

        "Mutable Default": {
            "cause": "Mutable default objects can be shared between calls.",
            "fix": "Use None as default and initialize inside function.",
            "example": "def add_item(item, items=None):\n    if items is None:\n        items = []\n    items.append(item)"
        },

        "Bare Exception": {
            "cause": "Bare except can hide unexpected errors.",
            "fix": "Catch a specific exception.",
            "example": "try:\n    operation()\nexcept ValueError as error:\n    print(error)"
        },

        "Syntax Error": {
            "cause": "Invalid Python syntax.",
            "fix": "Review the indicated line and correct the syntax.",
            "example": "# Check brackets, indentation and colons."
        }
    }

    return suggestions.get(
        bug_type,
        {
            "cause": "Potential coding issue detected.",
            "fix": "Review the relevant code.",
            "example": "# Review and test this section."
        }
    )
