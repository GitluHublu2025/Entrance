import requests
from bs4 import BeautifulSoup
import pandas as pd

# List of institutions with their admission portal URLs
institutions = [
    {"name": "IIT", "url": "https://jam.iitm.ac.in/"},
    {"name": "IISc", "url": "https://iisc.ac.in/admissions/"},
    {"name": "IIIT", "url": "https://www.iiit.ac.in/admissions/"},
    {"name": "NIT", "url": "https://josaa.nic.in/"},
    {"name": "BITS", "url": "https://www.bitsadmission.com/"},
    {"name": "Manipal", "url": "https://manipal.edu/entrance-exam.html"},
    {"name": "VIT", "url": "https://viteee.vit.ac.in/"},
    {"name": "SRM", "url": "https://applications.srmist.edu.in/"},
    {"name": "SSN", "url": "https://www.ssn.edu.in/admissions/"},
    {"name": "IIITD", "url": "https://www.iiitd.ac.in/admission"},
    {"name": "SNU", "url": "https://www.snuadmissions.com/"},
    {"name": "SVCE", "url": "https://www.svce.ac.in/admission/"},
]

# Empty list to collect structured data
admission_data = []

# Function to simulate data extraction
def fetch_admission_info(inst_name, url):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Dummy placeholders – ideally parse actual elements here
        return {
            "Institution": inst_name,
            "Admission Test Name": "JEE / Internal Exam",
            "Application Date": "TBD",
            "Entrance Exam Date": "TBD",
            "Admission Open": "TBD",
            "Admission Close": "TBD",
            "Tentative Course Cost (INR)": "TBD"
        }

    except Exception as e:
        print(f"Failed to fetch data for {inst_name}: {e}")
        return {
            "Institution": inst_name,
            "Admission Test Name": "Error",
            "Application Date": "Error",
            "Entrance Exam Date": "Error",
            "Admission Open": "Error",
            "Admission Close": "Error",
            "Tentative Course Cost (INR)": "Error"
        }

# Loop over institutions and fetch data
for inst in institutions:
    data = fetch_admission_info(inst["name"], inst["url"])
    admission_data.append(data)

# Convert to DataFrame
df = pd.DataFrame(admission_data)

# Display the table
print(df)

# Save to Excel/CSV if needed
df.to_csv("engineering_admissions_data.csv", index=False)
