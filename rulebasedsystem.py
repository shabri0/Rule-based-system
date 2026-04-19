#Write a program to designing base using rule based system

class KnowledgeBase:
    def __init__(self):
        self.rules = []

    def add_rule(self, condition, action):
        self.rules.append((condition, action))

    def query(self, facts):
        for condition, action in self.rules:
            if condition(facts):
                return action(facts)
        return "No matching rule found"


def is_student(facts):
    return facts.get("is_student", False)

def is_eligible_for_discount(facts):
    return facts.get("age", 0) < 18

def offer_discount(facts):
    return "Eligible for 10% discount"

def offer_student_discount(facts):
    return "Eligible for 20% discount"

kb = KnowledgeBase()
kb.add_rule(is_student, offer_student_discount)
kb.add_rule(is_eligible_for_discount, offer_discount)


facts = {"is_student": True, "age": 16}
print(kb.query(facts))  #Output: Eligible for 20% discount