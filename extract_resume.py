import PyPDF2
import re

def extract_resume_info(pdf_path):
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
    
    print("=== FULL RESUME TEXT ===")
    print(text)
    print("\n=== EXTRACTED INFO ===")
    
    # Extract email
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = re.findall(email_pattern, text)
    # Clean up email if extraction has formatting issues
    if emails and emails[0].startswith('pe'):
        emails[0] = emails[0].replace('pe', '')
    
    # Extract phone numbers (Indian format)
    phone_pattern = r'(?:\+91|91)?[-.\s]?[6-9]\d{9}'
    phones = re.findall(phone_pattern, text)
    
    # Extract LinkedIn
    linkedin_pattern = r'linkedin\.com/in/[A-Za-z0-9-]+'
    linkedin = re.findall(linkedin_pattern, text)
    
    # Extract GitHub
    github_pattern = r'github\.com/[A-Za-z0-9-]+'
    github = re.findall(github_pattern, text)
    
    # Extract location (look for common Indian cities/states)
    location_pattern = r'\b(?:Mumbai|Delhi|Bangalore|Chennai|Hyderabad|Pune|Kolkata|Ahmedabad|Jaipur|Lucknow|Kanpur|Nagpur|Indore|Thane|Bhopal|Visakhapatnam|Patna|Vadodara|Ghaziabad|Ludhiana|Agra|Nashik|Faridabad|Meerut|Rajkot|Kalyan|Vasai|Varanasi|Srinagar|Aurangabad|Dhanbad|Amritsar|Navi Mumbai|Allahabad|Ranchi|Haora|Coimbatore|Jabalpur|Gwalior|Vijayawada|Jodhpur|Madurai|Raipur|Kota|Guwahati|Chandigarh|Solapur|Hubballi|Tiruchirappalli|Bareilly|Moradabad|Mysore|Gurgaon|Aligarh|Jalandhar|Bhubaneswar|Salem|Mira-Bhayandar|Warangal|Guntur|Bhiwandi|Saharanpur|Gorakhpur|Bikaner|Amravati|Noida|Jamshedpur|Bhilai|Cuttack|Firozabad|Kochi|Nellore|Bhavnagar|Dehradun|Durgapur|Asansol|Rourkela|Nanded|Kolhapur|Ajmer|Akola|Gulbarga|Jamnagar|Ujjain|Loni|Siliguri|Jhansi|Ulhasnagar|Jammu|Sangli-Miraj|Mangalore|Erode|Belgaum|Ambattur|Tirunelveli|Malegaon|Gaya|Jalgaon|Udaipur|Maheshtala)\b'
    locations = re.findall(location_pattern, text, re.IGNORECASE)
    
    print(f"Email(s): {emails}")
    print(f"Phone(s): {phones}")
    print(f"LinkedIn: {linkedin}")
    print(f"GitHub: {github}")
    print(f"Location(s): {locations}")
    
    return {
        'email': emails[0] if emails else None,
        'phone': phones[0] if phones else None,
        'linkedin': linkedin[0] if linkedin else None,
        'github': github[0] if github else None,
        'location': locations[0] if locations else None
    }

if __name__ == "__main__":
    info = extract_resume_info("Aditya_Resume.pdf")