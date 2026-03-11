import time
import random
import string
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class InstagramAccountCreator:
    def __init__(self):
        # Setup Chrome driver with webdriver-manager
        service = Service(ChromeDriverManager().install())
        options = webdriver.ChromeOptions()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        self.driver = webdriver.Chrome(service=service, options=options)
        
        self.embux_url = "https://embux.io"
        self.instagram_url = "https://www.instagram.com/accounts/emailsignup/"
        
    def generate_random_string(self, length=8):
        """Generate random string for usernames/passwords"""
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
    
    def get_temp_email(self):
        """Get temporary email from embux.io"""
        print("Opening embux.io...")
        self.driver.get(self.embux_url)
        
        # Wait for page to load and get email
        try:
            # Look for email input field or display
            email_element = WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.XPATH, "//input[contains(@id,'email') or contains(@class,'email')]"))
            )
            temp_email = email_element.get_attribute('value') or email_element.get_attribute('placeholder')
            
            # If no value found, try to find displayed email
            if not temp_email or '@' not in temp_email:
                email_display = self.driver.find_element(By.XPATH, "//div[contains(text(),'@') or contains(@class,'email')]")
                temp_email = email_display.text
            
            print(f"Temporary email obtained: {temp_email}")
            return temp_email
            
        except Exception as e:
            print(f"Error getting email: {e}")
            # Fallback: manually copy email from page
            input("Please copy the temporary email from embux.io and press Enter...")
            return input("Enter the temporary email: ")
    
    def check_for_verification_code(self):
        """Check for verification code on embux.io"""
        print("Checking for verification code...")
        
        # Switch back to embux.io tab
        self.driver.get(self.embux_url)
        
        try:
            # Look for refresh/check button
            refresh_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Check') or contains(text(),'Refresh') or contains(@class,'refresh')]"))
            )
            refresh_button.click()
            time.sleep(3)
            
            # Look for verification code
            code_element = WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'code') or contains(text(),'code') or contains(text(),'verification')]"))
            )
            
            # Extract numeric code from text
            code_text = code_element.text
            import re
            code_match = re.search(r'\d{6}', code_text)
            
            if code_match:
                verification_code = code_match.group()
                print(f"Verification code found: {verification_code}")
                return verification_code
            else:
                print("No 6-digit code found in the text")
                return None
                
        except Exception as e:
            print(f"Error getting verification code: {e}")
            # Fallback: manual input
            return input("Please enter the verification code manually: ")
    
    def create_instagram_account(self):
        """Create Instagram account"""
        try:
            # Get temporary email
            temp_email = self.get_temp_email()
            
            # Generate account details
            password = "SecurePass123!" + self.generate_random_string(4)
            first_name = "kTm lovers of Maharashtra"
            username = "ktm_lovean_maharashtra_" + self.generate_random_string(4)
            
            print(f"Creating account with:")
            print(f"Email: {temp_email}")
            print(f"Username: {username}")
            print(f"Password: {password}")
            
            # Open Instagram signup
            print("Opening Instagram...")
            self.driver.get(self.instagram_url)
            
            # Fill out the form
            print("Filling out registration form...")
            
            # Email field
            email_field = WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.NAME, "emailOrPhone"))
            )
            email_field.clear()
            email_field.send_keys(temp_email)
            
            # Full name field
            full_name_field = self.driver.find_element(By.NAME, "fullName")
            full_name_field.clear()
            full_name_field.send_keys(first_name)
            
            # Username field
            username_field = self.driver.find_element(By.NAME, "username")
            username_field.clear()
            username_field.send_keys(username)
            
            # Password field
            password_field = self.driver.find_element(By.NAME, "password")
            password_field.clear()
            password_field.send_keys(password)
            
            # Submit form
            print("Submitting registration form...")
            submit_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Sign Up') or contains(@type,'submit')]"))
            )
            submit_button.click()
            
            # Wait for email verification step
            print("Waiting for email verification...")
            time.sleep(5)
            
            # Get verification code
            verification_code = self.check_for_verification_code()
            
            if verification_code:
                # Enter verification code
                print("Entering verification code...")
                code_field = WebDriverWait(self.driver, 15).until(
                    EC.presence_of_element_located((By.NAME, "email_confirmation_code"))
                )
                code_field.clear()
                code_field.send_keys(verification_code)
                
                # Submit verification
                verify_button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Verify') or contains(text(), 'Next')]"))
                )
                verify_button.click()
                
                print("Account created successfully!")
                print(f"Username: {username}")
                print(f"Password: {password}")
                print(f"Email: {temp_email}")
                
                return True
            else:
                print("Failed to get verification code")
                return False
                
        except Exception as e:
            print(f"Error during account creation: {e}")
            return False
    
    def close(self):
        """Close the browser"""
        self.driver.quit()

# Main execution
if __name__ == "__main__":
    print("Instagram Account Creator")
    print("=" * 40)
    print("Note: This is for educational purposes only.")
    print("Automated account creation may violate Instagram's terms of service.")
    print("=" * 40)
    
    creator = InstagramAccountCreator()
    
    try:
        success = creator.create_instagram_account()
        if success:
            print("\nAccount created successfully!")
            input("Press Enter to continue...")
        else:
            print("\nFailed to create account.")
            input("Press Enter to exit...")
    finally:
        creator.close()