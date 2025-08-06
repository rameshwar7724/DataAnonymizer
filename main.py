from langchain_experimental.data_anonymizer import PresidioReversibleAnonymizer

class ShatsaiAnonymizer:
    def __init__(self,faker_seed: int = 40):
        self.anonymizer = PresidioReversibleAnonymizer(
            analyzed_fields=["PERSON", "PHONE_NUMBER", "EMAIL_ADDRESS", "CREDIT_CARD"],
            faker_seed=faker_seed,
        )
        
    def anonymize(self, text: str) -> str:
        return self.anonymizer.anonymize(text)
    
    def deanonymize(self, text: str) -> str:
        return self.anonymizer.deanonymize(text)



service = ShatsaiAnonymizer()
TEXT = "My name is Slim Shady, call me at 313-666-7440 or email me at real.slim.shady@gmail.com. "
"By the way, my card number is: 4916 0387 9536 0861"

print("Anonymized text:", service.anonymize(TEXT))
print("De-anonymized text:", service.deanonymize(service.anonymize(TEXT)))