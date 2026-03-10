import re

class ContactExtractor:

    def extractEmail(self, text):

        email = re.findall(r'\S+@\S+', text)

        if email:
            return email[0]

        return None


    def extractPhone(self, text):

        phone = re.findall(r'\d{10}', text)

        if phone:
            return phone[0]

        return None