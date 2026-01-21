import sys
import json

def fill_template(template_path, data):
    """
    Fills a template file with data from a dictionary.
    Placeholders in the template should be like [Key].
    """
    try:
        with open(template_path, 'r') as f:
            template_content = f.read()
    except FileNotFoundError:
        return f"Error: Template file not found at {template_path}"

    for key, value in data.items():
        placeholder = f"[{key}]"
        template_content = template_content.replace(placeholder, str(value))
    
    return template_content

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python fill_template.py <template_path> '<json_data>'")
        sys.exit(1)

    template_file = sys.argv[1]
    json_string = sys.argv[2]

    try:
        data_dict = json.loads(json_string)
    except json.JSONDecodeError:
        print("Error: Invalid JSON data provided.")
        sys.exit(1)

    # Capitalize keys in data_dict to match placeholders like [Requester Name]
    capitalized_data = {key.replace('_', ' ').title(): value for key, value in data_dict.items()}

    filled_content = fill_template(template_file, capitalized_data)
    print(filled_content)
