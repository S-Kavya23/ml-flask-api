def validate_input(data):
    if not data:
        return False

    if "features" not in data:
        return False

    if not isinstance(data["features"], list):
        return False

    if len(data["features"]) != 4:
        return False

    return True