import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel('gemini-2.0-flash')


def summerize_email(email_text):
    prompt = f"""
    Read the following email and do two things:
    1) Summerize the email to 2 to 3 sentences.
    2) Extract action Items with deadlines and responsible people if any 
    Email: {email_text}
    """
    response = model.generate_content(prompt)
    return response.text


email ="""Thank you for your interest in the Trainee Software Developer position at Contour Software, a subsidiary of Constellation Software Inc. We are thrilled to have received your application.

Our talent acquisition team is in the process of reviewing the applications that we’ve received. Given the potential match between your skills and our needs, we anticipate moving forward with the next steps in our hiring process.

The next stage will involve a thorough review of your resume by the talent acquisition team. Should your profile align with our requirements, we will reach out to schedule an initial telephonic screening or an online assessment. This process typically takes 7 working days, and we appreciate your patience during this time. Please ensure to regularly check your inbox or spam folder for further communications from us.

About your Candidate Account:

We strongly encourage you to create a candidate account on our job portal to manage your job applications effectively. Please click here to set up your account and save your login details for easy access in the future.

Thank you for the time spent on your application and for considering Contour Software as your next employer.

Thanks,

Talent Acquisition Team
Contour Software Pvt. Ltd.
"""

print(summerize_email(email))