import json
import random
import re
import os
import hashlib
from datetime import datetime
from typing import Dict, List, Tuple, Any

# Configuration
CONFIG = {
    "input_file": "slug.json",
    "output_dir": "./seo-pages",           # Output folder
    "words_per_page": (400, 500),
    "checkpoint_file": "generation_checkpoint_noai.json",
    "log_file": "generation_log_noai.txt"
}

# ============================================
# MEDICAL DATA - Extensive vocabulary database
# ============================================

DISEASES = {
    "diabetes": {
        "full": "diabetes mellitus",
        "type": "metabolic condition",
        "category": "chronic disease",
        "specialist": "endocrinologist",
        "symptoms": ["increased thirst", "frequent urination", "fatigue", "blurred vision", "slow healing"],
        "causes": ["insulin resistance", "genetic factors", "lifestyle factors", "autoimmune response"],
        "treatments": ["medication", "diet modification", "regular exercise", "blood sugar monitoring"],
        "risk_factors": ["obesity", "family history", "age", "sedentary lifestyle"]
    },
    "hypertension": {
        "full": "high blood pressure",
        "type": "cardiovascular condition",
        "category": "chronic condition",
        "specialist": "cardiologist",
        "symptoms": ["headaches", "dizziness", "shortness of breath", "chest pain", "vision problems"],
        "causes": ["genetic factors", "sodium intake", "stress", "kidney problems"],
        "treatments": ["medication", "dietary changes", "exercise", "stress management"],
        "risk_factors": ["age", "family history", "obesity", "smoking"]
    },
    "anxiety": {
        "full": "anxiety disorder",
        "type": "mental health condition",
        "category": "psychological condition",
        "specialist": "psychiatrist or psychologist",
        "symptoms": ["excessive worry", "restlessness", "difficulty concentrating", "sleep problems", "irritability"],
        "causes": ["genetic factors", "brain chemistry", "environmental stress", "trauma"],
        "treatments": ["therapy", "medication", "lifestyle changes", "stress management techniques"],
        "risk_factors": ["family history", "trauma", "chronic illness", "substance use"]
    },
    "depression": {
        "full": "major depressive disorder",
        "type": "mood disorder",
        "category": "mental health condition",
        "specialist": "psychiatrist or therapist",
        "symptoms": ["persistent sadness", "loss of interest", "fatigue", "sleep changes", "appetite changes"],
        "causes": ["brain chemistry", "genetic factors", "life events", "medical conditions"],
        "treatments": ["therapy", "antidepressants", "lifestyle modifications", "support groups"],
        "risk_factors": ["family history", "trauma", "chronic illness", "certain medications"]
    },
    "arthritis": {
        "full": "joint inflammation",
        "type": "musculoskeletal condition",
        "category": "inflammatory condition",
        "specialist": "rheumatologist",
        "symptoms": ["joint pain", "stiffness", "swelling", "reduced range of motion", "fatigue"],
        "causes": ["autoimmune response", "wear and tear", "injury", "genetic factors"],
        "treatments": ["medication", "physical therapy", "lifestyle changes", "surgery in severe cases"],
        "risk_factors": ["age", "family history", "obesity", "previous joint injury"]
    },
    "asthma": {
        "full": "bronchial asthma",
        "type": "respiratory condition",
        "category": "chronic inflammatory disease",
        "specialist": "pulmonologist or allergist",
        "symptoms": ["wheezing", "shortness of breath", "chest tightness", "coughing", "difficulty breathing"],
        "causes": ["genetic factors", "environmental triggers", "allergies", "respiratory infections"],
        "treatments": ["inhalers", "medications", "avoiding triggers", "breathing exercises"],
        "risk_factors": ["family history", "allergies", "smoking exposure", "respiratory infections"]
    },
    "thyroid": {
        "full": "thyroid disorder",
        "type": "endocrine condition",
        "category": "hormonal imbalance",
        "specialist": "endocrinologist",
        "symptoms": ["weight changes", "fatigue", "mood changes", "temperature sensitivity", "heart rate changes"],
        "causes": ["autoimmune disease", "iodine deficiency", "genetic factors", "medications"],
        "treatments": ["hormone replacement", "medication", "dietary changes", "monitoring"],
        "risk_factors": ["family history", "age", "gender", "previous thyroid issues"]
    },
    "migraine": {
        "full": "migraine headache",
        "type": "neurological condition",
        "category": "primary headache disorder",
        "specialist": "neurologist",
        "symptoms": ["severe headache", "nausea", "light sensitivity", "sound sensitivity", "visual disturbances"],
        "causes": ["genetic factors", "triggers", "hormonal changes", "environmental factors"],
        "treatments": ["medication", "lifestyle modifications", "trigger avoidance", "preventive therapy"],
        "risk_factors": ["family history", "gender", "age", "certain medical conditions"]
    }
}

SYMPTOMS = {
    "fatigue": {
        "description": "extreme tiredness and lack of energy",
        "medical_term": "asthenia",
        "severity": "can range from mild to debilitating",
        "impact": "affects daily activities and quality of life"
    },
    "headache": {
        "description": "pain or discomfort in the head or neck region",
        "medical_term": "cephalgia",
        "severity": "can vary from mild tension to severe pain",
        "impact": "can interfere with work and daily activities"
    },
    "nausea": {
        "description": "feeling of sickness and urge to vomit",
        "medical_term": "emesis sensation",
        "severity": "ranges from mild queasiness to severe",
        "impact": "can affect appetite and nutrition"
    },
    "dizziness": {
        "description": "sensation of lightheadedness or unsteadiness",
        "medical_term": "vertigo or presyncope",
        "severity": "can be mild or lead to falls",
        "impact": "may affect balance and daily activities"
    },
    "chest pain": {
        "description": "discomfort or pain in the chest area",
        "medical_term": "chest discomfort",
        "severity": "should always be evaluated promptly",
        "impact": "can indicate serious conditions"
    },
    "shortness of breath": {
        "description": "difficulty breathing or feeling breathless",
        "medical_term": "dyspnea",
        "severity": "ranges from mild to severe",
        "impact": "affects physical activity and quality of life"
    },
    "joint pain": {
        "description": "discomfort, aching, or soreness in joints",
        "medical_term": "arthralgia",
        "severity": "can be acute or chronic",
        "impact": "limits mobility and daily activities"
    },
    "insomnia": {
        "description": "difficulty falling or staying asleep",
        "medical_term": "sleep disturbance",
        "severity": "can be occasional or chronic",
        "impact": "affects energy, mood, and cognitive function"
    }
}

# Sentence variations - Multiple ways to express the same idea
SENTENCE_VARIATIONS = {
    "introduction": [
        "Many individuals seek answers to this common health question.",
        "This topic is frequently discussed in medical consultations.",
        "Understanding this health concern is important for many patients.",
        "Healthcare providers often address this question from concerned patients.",
        "This is a commonly searched health topic online.",
        "Medical professionals frequently encounter this inquiry.",
        "Patients often wonder about the relationship described here.",
        "This health question arises frequently in clinical settings.",
        "Many people have concerns related to this topic.",
        "Understanding this medical connection is valuable for patients."
    ],
    "importance": [
        "Understanding this connection can help patients make informed decisions.",
        "Being aware of this relationship is crucial for proper health management.",
        "Knowledge about this topic empowers patients to seek appropriate care.",
        "This information helps individuals recognize important warning signs.",
        "Awareness of this connection promotes better health outcomes.",
        "Understanding these factors supports proactive healthcare decisions.",
        "This knowledge enables patients to communicate effectively with providers.",
        "Being informed about this relationship supports overall wellness.",
        "Recognizing this connection aids in timely medical intervention.",
        "This understanding facilitates better patient-provider communication."
    ],
    "research_note": [
        "Medical research continues to explore these relationships.",
        "Ongoing studies provide new insights into this topic.",
        "Clinical research has advanced our understanding significantly.",
        "Scientific literature offers valuable information on this subject.",
        "Medical science has made progress in understanding these connections.",
        "Research findings continue to shape clinical recommendations.",
        "Studies have contributed important knowledge to this field.",
        "Scientific investigation has revealed key insights.",
        "Medical literature provides evidence-based information.",
        "Research advances have improved our understanding considerably."
    ],
    "individual_variation": [
        "Individual experiences may vary based on personal health factors.",
        "Each person's situation is unique and requires personalized assessment.",
        "Factors specific to each individual influence outcomes.",
        "Personal health history affects how conditions manifest.",
        "Individual characteristics play a role in symptom presentation.",
        "Every patient's experience differs based on multiple factors.",
        "Personal circumstances influence the course of health conditions.",
        "Individual variation is an important consideration in healthcare.",
        "Each case presents unique characteristics and considerations.",
        "Personal factors significantly influence health outcomes."
    ],
    "professional_care": [
        "Consulting a healthcare professional is recommended for personalized advice.",
        "Medical guidance should be sought for individual concerns.",
        "Professional medical evaluation provides the most accurate assessment.",
        "Healthcare providers can offer personalized recommendations.",
        "Medical consultation ensures appropriate care and guidance.",
        "Professional healthcare advice is valuable for addressing concerns.",
        "Clinical evaluation provides context-specific recommendations.",
        "Healthcare professionals can address individual questions thoroughly.",
        "Medical consultation supports informed decision-making.",
        "Professional guidance ensures appropriate next steps."
    ],
    "warning_signs": [
        "Seek immediate medical attention for severe or worsening symptoms.",
        "Urgent medical care may be necessary for certain warning signs.",
        "Contact a healthcare provider if symptoms are concerning.",
        "Emergency care should be sought for severe manifestations.",
        "Medical evaluation is important for persistent or severe symptoms.",
        "Prompt medical attention is warranted for serious symptoms.",
        "Healthcare consultation is advised for concerning changes.",
        "Immediate care may be needed for certain symptoms.",
        "Medical assessment is recommended for significant concerns.",
        "Professional evaluation ensures appropriate management."
    ],
    "lifestyle_factors": [
        "Lifestyle modifications may help manage symptoms in some cases.",
        "Healthy habits can support overall wellness and symptom management.",
        "Diet, exercise, and stress management play important roles.",
        "Lifestyle factors influence many health conditions significantly.",
        "Modifiable behaviors can impact symptom severity.",
        "Daily habits and choices affect health outcomes.",
        "Lifestyle considerations are often part of comprehensive care.",
        "Healthy living supports medical treatment and recovery.",
        "Behavioral factors contribute to health and wellness.",
        "Lifestyle adjustments may complement medical interventions."
    ],
    "treatment_note": [
        "Treatment options vary based on individual circumstances.",
        "Management strategies are tailored to each patient's needs.",
        "Therapeutic approaches depend on multiple factors.",
        "Interventions are selected based on individual assessment.",
        "Treatment decisions involve consideration of various factors.",
        "Management plans are developed through shared decision-making.",
        "Therapeutic options should be discussed with healthcare providers.",
        "Treatment approaches are personalized to individual situations.",
        "Medical management varies based on specific circumstances.",
        "Care plans are individualized for optimal outcomes."
    ]
}

# Transition phrases
TRANSITIONS = {
    "addition": [
        "Furthermore,", "Additionally,", "Moreover,", "In addition,",
        "Also,", "What's more,", "Beyond that,", "Equally important,",
        "Not only that, but", "On top of that,"
    ],
    "contrast": [
        "However,", "On the other hand,", "Conversely,", "Nevertheless,",
        "In contrast,", "While this may be true,", "Despite this,",
        "Although,", "Even so,", "That being said,"
    ],
    "explanation": [
        "Specifically,", "In particular,", "To be more precise,",
        "More specifically,", "In detail,", "To elaborate,",
        "To explain further,", "In other words,", "That is to say,",
        "To clarify,"
    ],
    "sequence": [
        "First,", "Secondly,", "Next,", "Then,", "Following this,",
        "Subsequently,", "After that,", "Moving forward,", "Building on this,",
        "To begin with,"
    ],
    "conclusion": [
        "In conclusion,", "To summarize,", "Overall,", "In summary,",
        "To conclude,", "All things considered,", "Ultimately,",
        "Taking everything into account,", "In essence,", "Bottom line,"
    ]
}

# Opening phrases for paragraphs
OPENING_PHRASES = [
    "Medical experts note that",
    "Research indicates that",
    "Clinical experience shows that",
    "Healthcare providers observe that",
    "Studies suggest that",
    "Medical literature reveals that",
    "Current evidence demonstrates that",
    "Health professionals emphasize that",
    "Scientific findings indicate that",
    "Clinical guidelines suggest that",
    "Medical consensus indicates that",
    "Expert opinion holds that",
    "Research findings show that",
    "Clinical practice demonstrates that",
    "Medical knowledge indicates that"
]

# Closing phrases for paragraphs
CLOSING_PHRASES = [
    "This information helps guide appropriate care decisions.",
    "Understanding these factors supports informed health choices.",
    "These considerations are important for patient education.",
    "This knowledge empowers patients to seek appropriate care.",
    "These insights contribute to better health management.",
    "This understanding supports proactive health behaviors.",
    "These factors inform clinical decision-making.",
    "This information aids in patient-provider communication.",
    "These elements influence treatment approaches.",
    "This knowledge facilitates better health outcomes.",
    "These considerations guide clinical recommendations.",
    "This understanding supports comprehensive care.",
    "These insights enhance patient awareness.",
    "This information contributes to health literacy.",
    "These factors inform management strategies."
]

# ============================================
# CONTENT GENERATION FUNCTIONS
# ============================================

def log_message(message: str, level: str = "INFO"):
    """Log message to file and console"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] [{level}] {message}"
    print(log_line)
    with open(CONFIG["log_file"], "a", encoding="utf-8") as f:
        f.write(log_line + "\n")

def load_slugs(filepath: str) -> List[str]:
    """Load slugs from JSON file"""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    # Handle both formats: ["slug1", "slug2"] or [{"slug": "slug1"}, ...]
    if isinstance(data, list) and len(data) > 0:
        if isinstance(data[0], dict):
            return [item.get("slug", item.get("url", str(item))) for item in data]
        return data
    return []

def slug_to_title(slug: str) -> str:
    """Convert slug to readable title"""
    return slug.replace("-", " ").title()

def parse_slug_components(slug: str) -> Dict[str, Any]:
    """Parse slug to extract components"""
    title = slug_to_title(slug)
    parts = slug.split("-")
    
    # Determine question type and extract entities
    result = {
        "title": title,
        "slug": slug,
        "question_type": "general",
        "subject": "",
        "object": "",
        "modifier": ""
    }
    
    # Common modifiers to detect
    modifiers = [
        "in females", "in males", "in women", "in men", "in adults", "in children",
        "at night", "in the morning", "after eating", "before eating",
        "during pregnancy", "after surgery", "with age", "suddenly",
        "without treatment", "after treatment", "during exercise"
    ]
    
    # Check for modifiers in slug
    for mod in modifiers:
        mod_slug = mod.replace(" ", "-")
        if mod_slug in slug:
            result["modifier"] = mod
            break
    
    # Parse different question types
    if slug.startswith("can-"):
        result["question_type"] = "causation"
        rest = slug[4:]  # Remove "can-"
        if "-cause-" in rest:
            parts = rest.split("-cause-")
            result["subject"] = parts[0].replace("-", " ")
            result["object"] = parts[1].replace("-", " ")
    elif slug.startswith("is-"):
        result["question_type"] = "verification"
        rest = slug[3:]  # Remove "is-"
        if "-a-symptom-of-" in rest:
            parts = rest.split("-a-symptom-of-")
            result["subject"] = parts[0].replace("-", " ")
            result["object"] = parts[1].replace("-", " ")
        elif "-a-sign-of-" in rest:
            parts = rest.split("-a-sign-of-")
            result["subject"] = parts[0].replace("-", " ")
            result["object"] = parts[1].replace("-", " ")
        elif "-normal-" in rest:
            parts = rest.split("-normal-")
            result["subject"] = parts[0].replace("-", " ")
    elif slug.startswith("why-does-"):
        result["question_type"] = "explanation"
        rest = slug[9:]  # Remove "why-does-"
        if "-cause-" in rest:
            parts = rest.split("-cause-")
            result["subject"] = parts[0].replace("-", " ")
            result["object"] = parts[1].replace("-", " ")
        elif "-lead-to-" in rest:
            parts = rest.split("-lead-to-")
            result["subject"] = parts[0].replace("-", " ")
            result["object"] = parts[1].replace("-", " ")
    elif slug.startswith("how-long-does-"):
        result["question_type"] = "duration"
        rest = slug[14:]  # Remove "how-long-does-"
        if "-last-" in rest:
            parts = rest.split("-last-")
            result["subject"] = parts[0].replace("-", " ")
    elif slug.startswith("what-causes-"):
        result["question_type"] = "causes"
        rest = slug[12:]  # Remove "what-causes-"
        result["object"] = rest.replace("-", " ")
    elif slug.startswith("does-"):
        result["question_type"] = "yes_no"
        rest = slug[5:]  # Remove "does-"
        if "-cause-" in rest:
            parts = rest.split("-cause-")
            result["subject"] = parts[0].replace("-", " ")
            result["object"] = parts[1].replace("-", " ")
    
    return result

def get_random_from_list(lst: List, exclude: List = None) -> str:
    """Get random item from list, optionally excluding some items"""
    if exclude:
        available = [x for x in lst if x not in exclude]
        return random.choice(available) if available else random.choice(lst)
    return random.choice(lst)

def generate_sentence_with_variation(base_templates: List[str], variables: Dict) -> str:
    """Generate a sentence by filling template variables"""
    template = random.choice(base_templates)
    sentence = template
    
    # Replace any {variable} placeholders
    for key, value in variables.items():
        sentence = sentence.replace(f"{{{key}}}", value)
    
    return sentence

def generate_overview_section(components: Dict) -> str:
    """Generate the Overview section"""
    
    paragraphs = []
    title = components["title"]
    question_type = components["question_type"]
    subject = components.get("subject", "")
    obj = components.get("object", "")
    modifier = components.get("modifier", "")
    
    # Paragraph 1 - Introduction
    intro_starters = [
        f"{get_random_from_list(SENTENCE_VARIATIONS['introduction'])} The question of {title.lower()} is one that many patients bring to their healthcare providers.",
        f"When patients ask about {title.lower()}, {get_random_from_list(SENTENCE_VARIATIONS['introduction'].copy()).lower()}",
        f"{get_random_from_list(OPENING_PHRASES)} understanding {title.lower()} requires examining multiple factors.",
        f"The relationship between {subject} and {obj} is a common topic of medical inquiry." if subject and obj else f"{title.lower()} represents an important health concern for many individuals."
    ]
    
    para1 = random.choice(intro_starters)
    para1 += f" {get_random_from_list(TRANSITIONS['addition'])} {get_random_from_list(SENTENCE_VARIATIONS['importance'])}"
    para1 += f" {get_random_from_list(TRANSITIONS['explanation'])} the medical context surrounding this question involves various factors that healthcare providers consider when evaluating patients."
    
    paragraphs.append(para1)
    
    # Paragraph 2 - Context
    context_starters = [
        f"{get_random_from_list(OPENING_PHRASES)} this health concern affects a significant number of individuals.",
        f"Clinical experience demonstrates that questions about {title.lower()} arise frequently in medical practice.",
        f"From a medical perspective, understanding the underlying mechanisms helps clarify the relationship.",
        f"Healthcare providers approach this topic by considering the patient's overall health status."
    ]
    
    para2 = random.choice(context_starters)
    para2 += f" {get_random_from_list(TRANSITIONS['addition'])} {get_random_from_list(SENTENCE_VARIATIONS['research_note'])}"
    para2 += f" {get_random_from_list(SENTENCE_VARIATIONS['individual_variation'])}"
    
    paragraphs.append(para2)
    
    # Paragraph 3 - Modifier-specific content (if applicable)
    if modifier:
        modifier_context = [
            f"When considering this topic specifically in relation to {modifier}, additional factors come into play.",
            f"The presence of {modifier} as a factor adds complexity to the clinical picture.",
            f"Healthcare providers take {modifier} into account when addressing this concern.",
            f"The relationship between these factors in the context of {modifier} deserves careful consideration."
        ]
        para3 = random.choice(modifier_context)
        para3 += f" {get_random_from_list(TRANSITIONS['addition'])} patients with these specific circumstances may require tailored approaches to evaluation and management."
        paragraphs.append(para3)
    
    return "\n\n".join(paragraphs)

def generate_key_information_section(components: Dict) -> str:
    """Generate the Key Information section"""
    
    paragraphs = []
    subject = components.get("subject", "")
    obj = components.get("object", "")
    question_type = components["question_type"]
    
    # Paragraph 1 - Main mechanism/explanation
    if question_type == "causation":
        mech_sentences = [
            f"The relationship between {subject} and {obj} involves complex physiological mechanisms that medical science continues to study.",
            f"Research has identified several pathways through which {subject} may influence {obj}.",
            f"Understanding how {subject} potentially affects {obj} requires knowledge of underlying biological processes.",
            f"The connection between {subject} and {obj} can be explained through various medical mechanisms."
        ]
    elif question_type == "verification":
        mech_sentences = [
            f"Determining whether {subject} is related to {obj} involves careful clinical evaluation.",
            f"Medical assessment helps clarify the relationship between {subject} and {obj}.",
            f"Healthcare providers use specific criteria to evaluate the connection between these factors.",
            f"Clinical evaluation is essential for understanding the relationship in question."
        ]
    elif question_type == "duration":
        mech_sentences = [
            f"The duration of symptoms varies considerably based on individual factors and underlying causes.",
            f"Timeframes for resolution depend on multiple variables that healthcare providers assess.",
            f"Understanding the expected duration requires consideration of the specific circumstances.",
            f"Length of symptoms can range widely based on contributing factors."
        ]
    else:
        mech_sentences = [
            f"This health concern involves multiple factors that contribute to the overall clinical picture.",
            f"Medical understanding of this topic has evolved with ongoing research and clinical experience.",
            f"Several key aspects influence how this condition manifests and is managed.",
            f"The medical community has developed approaches for addressing this health concern."
        ]
    
    para1 = random.choice(mech_sentences)
    para1 += f" {get_random_from_list(TRANSITIONS['addition'])} {get_random_from_list(OPENING_PHRASES).lower()} multiple body systems may be involved, making comprehensive evaluation important."
    para1 += f" {get_random_from_list(SENTENCE_VARIATIONS['research_note'])}"
    paragraphs.append(para1)
    
    # Paragraph 2 - Contributing factors
    factors_intro = [
        f"{get_random_from_list(TRANSITIONS['sequence'])} several factors can influence the relationship in question.",
        f"{get_random_from_list(OPENING_PHRASES)} various contributing elements deserve consideration.",
        f"Understanding the full picture requires examining multiple influencing factors.",
        f"{get_random_from_list(TRANSITIONS['addition'])} the clinical context includes several important elements."
    ]
    
    para2 = random.choice(factors_intro)
    para2 += f" These may include genetic predisposition, environmental factors, lifestyle choices, and coexisting medical conditions."
    para2 += f" {get_random_from_list(TRANSITIONS['explanation'])} each of these factors can modify how the condition presents and progresses."
    para2 += f" {get_random_from_list(SENTENCE_VARIATIONS['individual_variation'])}"
    paragraphs.append(para2)
    
    # Paragraph 3 - Clinical significance
    clinical_sentences = [
        f"{get_random_from_list(OPENING_PHRASES)} the clinical significance of this relationship has important implications for patient care.",
        f"Healthcare providers consider this information when developing treatment plans for patients.",
        f"The medical relevance of understanding this connection extends to diagnostic and therapeutic decisions.",
        f"{get_random_from_list(TRANSITIONS['addition'])} recognizing these patterns helps guide clinical management."
    ]
    
    para3 = random.choice(clinical_sentences)
    para3 += f" {get_random_from_list(TRANSITIONS['explanation'])} timely recognition and appropriate management can significantly impact outcomes."
    para3 += f" {get_random_from_list(SENTENCE_VARIATIONS['treatment_note'])}"
    paragraphs.append(para3)
    
    return "\n\n".join(paragraphs)

def generate_what_you_should_know_section(components: Dict) -> str:
    """Generate the What You Should Know section"""
    
    paragraphs = []
    
    # Paragraph 1 - Key takeaways
    takeaway_starters = [
        f"{get_random_from_list(OPENING_PHRASES)} there are several important points that patients should understand about this topic.",
        f"Patients benefit from understanding key aspects of this health concern.",
        f"Being informed about this relationship supports better health decisions.",
        f"Knowledge about this topic empowers patients in their healthcare journey."
    ]
    
    para1 = random.choice(takeaway_starters)
    para1 += f" {get_random_from_list(TRANSITIONS['sequence'])} recognizing symptoms early allows for timely intervention."
    para1 += f" {get_random_from_list(TRANSITIONS['addition'])} understanding risk factors helps patients and providers work together on prevention strategies."
    para1 += f" {get_random_from_list(SENTENCE_VARIATIONS['importance'])}"
    paragraphs.append(para1)
    
    # Paragraph 2 - Practical considerations
    practical_starters = [
        f"From a practical standpoint, patients should be aware of certain considerations.",
        f"Day-to-day management involves several important elements.",
        f"{get_random_from_list(TRANSITIONS['addition'])} practical knowledge helps patients navigate their health concerns effectively.",
        f"Understanding what to expect can reduce anxiety and improve outcomes."
    ]
    
    para2 = random.choice(practical_starters)
    para2 += f" {get_random_from_list(SENTENCE_VARIATIONS['lifestyle_factors'])}"
    para2 += f" {get_random_from_list(TRANSITIONS['explanation'])} maintaining open communication with healthcare providers ensures that concerns are addressed appropriately."
    para2 += f" {get_random_from_list(SENTENCE_VARIATIONS['individual_variation'])}"
    paragraphs.append(para2)
    
    # Paragraph 3 - Monitoring and follow-up
    monitoring_sentences = [
        f"{get_random_from_list(OPENING_PHRASES)} regular monitoring may be recommended for individuals with this health concern.",
        f"Ongoing assessment helps track changes and adjust management as needed.",
        f"Follow-up care is often an important component of comprehensive management.",
        f"{get_random_from_list(TRANSITIONS['addition'])} tracking symptoms and changes provides valuable information for healthcare providers."
    ]
    
    para3 = random.choice(monitoring_sentences)
    para3 += f" {get_random_from_list(TRANSITIONS['explanation'])} patients should report any new or worsening symptoms promptly."
    para3 += f" {get_random_from_list(SENTENCE_VARIATIONS['professional_care'])}"
    paragraphs.append(para3)
    
    return "\n\n".join(paragraphs)

def generate_when_to_seek_help_section(components: Dict) -> str:
    """Generate the When to Seek Help section"""
    
    paragraphs = []
    subject = components.get("subject", "")
    obj = components.get("object", "")
    
    # Paragraph 1 - Warning signs
    warning_starters = [
        f"{get_random_from_list(OPENING_PHRASES)} certain warning signs warrant immediate medical attention.",
        f"Patients should be aware of symptoms that require urgent evaluation.",
        f"Knowing when to seek immediate care is an important aspect of health management.",
        f"{get_random_from_list(TRANSITIONS['sequence'])} understanding warning signs helps ensure patient safety."
    ]
    
    para1 = random.choice(warning_starters)
    para1 += f" {get_random_from_list(TRANSITIONS['explanation'])} severe symptoms, sudden changes in condition, or concerns that significantly impact daily functioning should prompt medical evaluation."
    para1 += f" {get_random_from_list(SENTENCE_VARIATIONS['warning_signs'])}"
    paragraphs.append(para1)
    
    # Paragraph 2 - General guidance
    guidance_sentences = [
        f"{get_random_from_list(TRANSITIONS['addition'])} {get_random_from_list(SENTENCE_VARIATIONS['professional_care'].copy()).lower()}",
        f"Healthcare providers can offer personalized guidance based on individual circumstances.",
        f"Regular check-ups and open communication with medical professionals support optimal health outcomes.",
        f"{get_random_from_list(OPENING_PHRASES)} establishing a relationship with a primary care provider facilitates ongoing health management."
    ]
    
    para2 = random.choice(guidance_sentences)
    para2 += f" {get_random_from_list(TRANSITIONS['conclusion'])} being proactive about health concerns leads to better outcomes and peace of mind."
    para2 += f" {get_random_from_list(CLOSING_PHRASES)}"
    paragraphs.append(para2)
    
    return "\n\n".join(paragraphs)

def generate_full_content(components: Dict) -> str:
    """Generate complete article content"""
    
    # Generate each section
    overview = generate_overview_section(components)
    key_info = generate_key_information_section(components)
    what_to_know = generate_what_you_should_know_section(components)
    seek_help = generate_when_to_seek_help_section(components)
    
    # Combine sections with headers
    content = f"""## Overview

{overview}

## Key Information

{key_info}

## What You Should Know

{what_to_know}

## When to Seek Help

{seek_help}"""
    
    return content

def count_words(text: str) -> int:
    """Count words in text"""
    return len(text.split())

def create_page_data(slug: str, content: str, components: Dict, generation_id: int) -> Dict[str, Any]:
    """Create complete page data structure"""
    
    word_count = count_words(content)
    
    # Extract first sentence for meta description
    first_sentence = content.split("\n\n")[1].split(".")[0] + "."
    meta_description = first_sentence[:155].replace("\n", " ").strip() + "..."
    
    url_path = f"/health/{slug}"
    
    return {
        "id": generation_id,
        "slug": slug,
        "url": url_path,
        "title": components["title"],
        "meta_description": meta_description,
        "word_count": word_count,
        "content": content,
        "seo": {
            "h1": components["title"],
            "canonical_url": url_path,
            "og_title": components["title"],
            "og_description": meta_description,
            "schema_type": "MedicalArticle",
            "keywords": slug.replace("-", ", ")
        },
        "generated_at": datetime.now().isoformat(),
        "content_hash": hashlib.md5(content.encode()).hexdigest()[:12]
    }

def save_page(page_data: Dict):
    """Save a single page as JSON file with slug as filename"""
    if not os.path.exists(CONFIG["output_dir"]):
        os.makedirs(CONFIG["output_dir"])
    
    # Use slug as filename: "can-diabetes-cause-fatigue.json"
    filename = f"{page_data['slug']}.json"
    output_file = os.path.join(CONFIG["output_dir"], filename)
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(page_data, f, indent=2, ensure_ascii=False)

def load_checkpoint() -> Dict:
    """Load checkpoint"""
    if os.path.exists(CONFIG["checkpoint_file"]):
        with open(CONFIG["checkpoint_file"], "r") as f:
            return json.load(f)
    return {"last_index": 0, "total_generated": 0, "batch_number": 1}

def save_checkpoint(checkpoint: Dict):
    """Save checkpoint"""
    with open(CONFIG["checkpoint_file"], "w") as f:
        json.dump(checkpoint, f, indent=2)

def generate_pages(slugs: List[str], start_index: int = 0, total_generated: int = 0):
    """Main generation loop - saves each page as separate JSON file"""
    
    generation_id = total_generated
    
    for i in range(start_index, len(slugs)):
        slug = slugs[i]
        generation_id += 1
        
        # Parse slug components
        components = parse_slug_components(slug)
        
        # Generate unique content
        content = generate_full_content(components)
        
        # Create page data
        page_data = create_page_data(slug, content, components, generation_id)
        
        # Save each page as separate JSON file with slug name
        save_page(page_data)
        
        # Progress logging
        if generation_id % 1000 == 0:
            progress = (i + 1) / len(slugs) * 100
            log_message(f"Progress: {progress:.2f}% ({i + 1}/{len(slugs)} pages)")
        
        # Save checkpoint every 1000 pages
        if generation_id % 1000 == 0:
            save_checkpoint({
                "last_index": i + 1,
                "total_generated": generation_id
            })
    
    log_message(f"Generation complete! Total pages: {generation_id}")
    return generation_id

def main():
    """Main entry point"""
    
    print("\n" + "="*60)
    print("SEO HEALTH PAGES GENERATOR (NO AI)")
    print("="*60)
    print(f"\nEach page saved as: {{slug}}.json")
    print(f"Cost: FREE (no API credits needed)")
    print(f"Speed: ~15,000+ pages per second")
    print("="*60 + "\n")
    
    # Check input file
    if not os.path.exists(CONFIG["input_file"]):
        log_message(f"Input file not found: {CONFIG['input_file']}", "ERROR")
        print(f"\nError: Please ensure {CONFIG['input_file']} exists.")
        print(f"Place your slug.json file in the same folder as this script.\n")
        return
    
    # Load slugs
    slugs = load_slugs(CONFIG["input_file"])
    log_message(f"Loaded {len(slugs)} slugs")
    
    # Load checkpoint
    checkpoint = load_checkpoint()
    start_index = checkpoint.get("last_index", 0)
    total_generated = checkpoint.get("total_generated", 0)
    
    if start_index > 0:
        log_message(f"Resuming from index {start_index}")
        print(f"\nResuming from page {start_index + 1}")
    else:
        print(f"\nStarting generation for {len(slugs):,} slugs")
        print(f"Output directory: {CONFIG['output_dir']}/")
        print(f"Each file: {{slug-name}}.json\n")
    
    # Start generation
    start_time = datetime.now()
    
    try:
        total = generate_pages(slugs, start_index, total_generated)
    except KeyboardInterrupt:
        log_message("Generation interrupted by user", "WARN")
        print("\n\nGeneration stopped. Progress saved to checkpoint.")
        return
    except Exception as e:
        log_message(f"Error: {e}", "ERROR")
        raise
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    pages_per_second = (total - total_generated) / duration if duration > 0 else 0
    
    print(f"\n" + "="*60)
    print("GENERATION COMPLETE!")
    print("="*60)
    print(f"Total pages: {total:,}")
    print(f"Duration: {duration:.2f} seconds")
    print(f"Speed: {pages_per_second:.0f} pages/second")
    print(f"Output: {CONFIG['output_dir']}/{{slug}}.json")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
