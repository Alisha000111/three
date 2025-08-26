import re
class ProductSuggester:
    def __init__(self):
        self.product_database = {
            'headache': {
                'product': 'Pain Relief Tablets',
                'description': 'Fast-acting pain relief for headaches and migraines',
                'why': 'These tablets contain ibuprofen which helps reduce inflammation and relieve headache pain.'
            },
            'cold': {
                'product': 'Cold & Flu Medicine',
                'description': 'Multi-symptom relief for cold and flu',
                'why': 'This medicine combines decongestants, pain relievers, and antihistamines to address multiple cold symptoms.'
            },
            'cough': {
                'product': 'Cough Syrup',
                'description': 'Soothing relief for dry and chesty coughs',
                'why': 'The syrup contains ingredients that suppress cough reflexes and soothe throat irritation.'
            },
            'fever': {
                'product': 'Fever Reducer',
                'description': 'Lowers fever and relieves minor aches',
                'why': 'Contains acetaminophen which is effective at reducing fever and relieving discomfort.'
            },
            'allergy': {
                'product': 'Antihistamine Tablets',
                'description': 'Relief from seasonal allergy symptoms',
                'why': 'Blocks histamine receptors to reduce allergic reactions like sneezing, itching, and runny nose.'
            },
            'indigestion': {
                'product': 'Antacid Tablets',
                'description': 'Fast relief from heartburn and indigestion',
                'why': 'Neutralizes stomach acid to provide quick relief from digestive discomfort.'
            },
            'skin': {
                'product': 'Healing Ointment',
                'description': 'Soothes and protects dry, irritated skin',
                'why': 'Forms a protective barrier that locks in moisture and helps skin heal.'
            },
            'vitamin': {
                'product': 'Multivitamin Supplement',
                'description': 'Daily essential vitamins and minerals',
                'why': 'Provides nutritional support to maintain overall health and boost immunity.'
            },
            'sleep': {
                'product': 'Sleep Aid Tablets',
                'description': 'Gentle help for occasional sleeplessness',
                'why': 'Contains natural ingredients like melatonin that help regulate sleep cycles.'
            },
            'stress': {
                'product': 'Stress Relief Supplement',
                'description': 'Helps reduce stress and promote relaxation',
                'why': 'Contains adaptogens and natural ingredients that help your body manage stress.'
            }
        }   
    def suggest_product(self, user_input):
        """Analyze user input and suggest appropriate products"""
        user_input = user_input.lower()
        suggested_products = []
        for keyword, product_info in self.product_database.items():
            if re.search(r'\b' + re.escape(keyword) + r'\b', user_input):
                suggested_products.append(product_info)
        if not suggested_products:
            return "I'm not sure what product would help best. Could you describe your symptoms in more detail?"
        response = "Based on your needs, I recommend:\n\n"
        for product in suggested_products:
            response += f"• {product['product']}: {product['description']}\n"
            response += f"  Why: {product['why']}\n\n"
        response += "Please consult with a pharmacist for proper dosage and to ensure this is right for you."
        return response
if __name__ == "__main__":
    agent = ProductSuggester()
    test_cases = [
        "I have a headache",
        "I'm coughing a lot",
        "I have fever and cold",
        "My skin is very dry",
        "I can't sleep at night"
    ]
    for case in test_cases:
        print(f"User: {case}")
        print(f"Agent: {agent.suggest_product(case)}")
        print("-" * 50)