

def process(parsed_data):
    for panel in parsed_data["Panels"]:
        panel['characters'] = []
        panel["dialogue"] = ""
        panel["action"] = "idle"    
    return parsed_data