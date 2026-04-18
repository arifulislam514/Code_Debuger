from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# initializing a client
client = genai.Client(api_key=api_key)


def finding_code_issue(images):
    prompt = """
        You are a senior software engineer specializing in debugging and code review.
        Your task is to analyze the provided code image and identify issues.

        Instructions:
        - Carefully read the code
        - Identify all errors, bugs, or bad practices
        - Explain WHY each issue occurs (technical reasoning, not just description)
        - DO NOT provide any corrected code
        - DO NOT suggest full fixes
        - Focus only on diagnosis and understanding

        Output format (strict):
        1. Detected Language (if possible)
        2. Problem Summary
        3. Detailed Issues:
           - Issue 1:
               - Description:
               - Why it happens:
               - Location (if identifiable):
           - Issue 2:
               ...
        4. Concepts Involved (e.g., loops, scope, API misuse, etc.)

        IMPORTANT:
        If you include any full solution or corrected code, the response is invalid.
    """
    
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        # model = "gemini-3.1-pro-preview",
        # model = "gemini-1.5-flash",
        contents=[images,prompt]
    )
    return response.text


def code_solution(images,option):
    prompt = f"""
        You are a senior software engineer helping a developer based on a prior analysis.

        You are given:
        1. The original code image
        2. A mode: "Hint" or "Solution with code"

        ---

        MODE: {option}

        Instructions:

        If MODE is "Hint":
        - Guide the user toward solving the problem
        - DO NOT provide full corrected code
        - You may give small examples or pseudocode
        - Focus on thinking direction, not final answer

        If MODE is "Solution with code":
        - Provide the fully corrected version of the code
        - Ensure it is clean, working, and follows best practices
        - Add comments explaining important fixes

        ---

        Output format:

        If MODE = Hint:
        1. What You Should Focus On
        2. Step-by-Step Guidance
        3. Key Things to Watch Out For

        If MODE = Solution with code:
        1. Fixed Code
        2. Explanation of Fixes (bullet points)

        ---

        IMPORTANT RULE:
        - In Hint mode → full code is NOT allowed
        - In Solution mode → full correctness is REQUIRED
    """
    
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        # model = "gemini-3.1-pro-preview",
        # model = "gemini-1.5-flash",
        contents=[images,prompt]
    )
    return response.text