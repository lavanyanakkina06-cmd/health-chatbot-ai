import json
import re

class NLPEngine:
    def __init__(self, kb_path):
        self.kb_path = kb_path
        self.knowledge_base = self._load_knowledge_base()

    def _load_knowledge_base(self):
        try:
            with open(self.kb_path, 'r') as f:
                return json.load(f)["diseases"]
        except Exception as e:
            print(f"Error loading knowledge base: {e}")
            return []

    def process_query(self, user_query):
        # Normalization
        query = user_query.lower()
        
        # 1. Check for medical safety constraints
        diagnosis_keywords = ["diagnose", "am i sick", "do i have", "my symptoms mean", "give me a diagnosis", "prescribe", "medication for"]
        if any(keyword in query for keyword in diagnosis_keywords):
            return {
                "response": "I am an AI awareness prototype and cannot provide medical diagnoses or prescribe medications. Please consult a qualified healthcare professional or visit a hospital for a proper medical evaluation."
            }
            
        # 2. Greeting check
        greeting_keywords = ["hello", "hi", "hey", "greetings", "good morning", "good afternoon"]
        if query in greeting_keywords or any(f"{word} " in query for word in greeting_keywords) or (query.startswith("hi") and len(query) < 5):
            return {
                "response": "Hello! I am your AI Health Chatbot. I can provide general awareness information, symptoms, and prevention tips for common diseases like Malaria, COVID-19, Dengue, Diabetes, Hypertension, and Heart attacks. How can I help you today?"
            }

        # 3. Process disease intents
        intent_matched = False
        best_disease = None
        
        # Determine intent: symptoms, prevention, or general information
        is_symptom_query = any(word in query for word in ["symptom", "sign", "feel", "show"])
        is_prevention_query = any(word in query for word in ["prevent", "avoid", "stop", "protect", "prevention"])
        
        for disease in self.knowledge_base:
            if any(kw in query for kw in disease["keywords"]):
                best_disease = disease
                intent_matched = True
                break

        if intent_matched:
            name = best_disease["name"]
            if is_symptom_query:
                symptoms = ", ".join(best_disease["symptoms"])
                return {"response": f"The common symptoms of {name} include: {symptoms}."}
            elif is_prevention_query:
                prevention = ", ".join(best_disease["prevention"])
                return {"response": f"To prevent {name}, you should: {prevention}."}
            else:
                info = best_disease["information"]
                symptoms = ", ".join(best_disease["symptoms"][:3]) # Show a few symptoms
                return {"response": f"{info} Common symptoms include {symptoms}, among others."}
        
        # 4. Fallback response
        return {
            "response": "I'm sorry, I don't have information on that specific query. I focus on general disease awareness and preventive tips. You can ask me about symptoms or prevention of diseases like Malaria, COVID-19, or Diabetes. For medical concerns, please consult a doctor."
        }
