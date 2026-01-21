import re
import json
import sys

def parse_email(email_body):
    """
    Parses an email body to identify its category and extract key entities.
    """
    results = {
        'category': 'unknown',
        'student_id': None,
        'name': None,
        'keywords': []
    }

    # Simple categorization based on keywords
    if re.search(r'\b(verify|verification)\b', email_body, re.IGNORECASE):
        results['category'] = 'verification'
    elif re.search(r'\b(admission|admissions)\b', email_body, re.IGNORECASE):
        results['category'] = 'admission_query'
    elif re.search(r'\b(fee|payment)\b', email_body, re.IGNORECASE):
        results['category'] = 'fee_query'

    # Extract potential Student ID (assumes formats like 12345, CS-12345, 2023-CS-123)
    student_id_match = re.search(r'\b([A-Z]{2,4}-)?\d{4,8}\b', email_body)
    if student_id_match:
        results['student_id'] = student_id_match.group(0)

    # Extract potential Name (looks for "Name:" or "Student Name:")
    name_match = re.search(r'Name:\s*([A-Za-z\s]+)', email_body, re.IGNORECASE)
    if name_match:
        results['name'] = name_match.group(1).strip()

    # Find all keywords for context
    results['keywords'] = re.findall(r'\b\w{4,}\b', email_body.lower())

    return results

if __name__ == "__main__":
    if len(sys.argv) > 1:
        email_content = sys.argv[1]
    else:
        # Read from stdin if no argument is provided
        email_content = sys.stdin.read()
    
    parsed_data = parse_email(email_content)
    print(json.dumps(parsed_data, indent=2))
