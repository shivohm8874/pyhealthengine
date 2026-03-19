import json
import random
import time
from typing import Set, List, Dict
from itertools import product

# ============================================================================
# COMPREHENSIVE DATA DICTIONARIES
# ============================================================================

# Disease to symptom mappings (medically accurate relationships)
DISEASE_SYMPTOM_MAP = {
    # Cardiovascular
    "anemia": ["fatigue", "dizziness", "headache", "shortness of breath", "pale skin", "chest pain", 
               "cold hands and feet", "irregular heartbeat", "weakness", "brain fog", "hair loss", 
               "brittle nails", "restless legs", "rapid heartbeat", "lightheadedness", "difficulty concentrating",
               "cramps", "tingling", "pale nails", "fast heartbeat", "low energy", "fainting"],
    "hypertension": ["headache", "dizziness", "chest pain", "shortness of breath", "nosebleeds", 
                     "blurred vision", "fatigue", "irregular heartbeat", "anxiety", "ringing in ears",
                     "flushed face", "blood spots in eyes", "heart palpitations", "difficulty sleeping",
                     "facial flushing", "pounding in chest", "vision problems"],
    "hypotension": ["dizziness", "fainting", "blurred vision", "nausea", "fatigue", "weakness", 
                    "confusion", "headache", "cold clammy skin", "depression", "lack of concentration",
                    "lightheadedness", "rapid shallow breathing", "neck pain", "thirst"],
    "heart disease": ["chest pain", "shortness of breath", "fatigue", "dizziness", "swelling in legs",
                      "irregular heartbeat", "weakness", "nausea", "sweating", "palpitations", "anxiety",
                      "cough", "chest tightness", "chest pressure", "left arm pain", "jaw pain"],
    "arrhythmia": ["palpitations", "dizziness", "fainting", "chest pain", "shortness of breath",
                   "fatigue", "weakness", "anxiety", "sweating", "irregular heartbeat", "heart racing",
                   "skipped beats", "fluttering in chest", "slow heartbeat", "fast heartbeat"],
    "heart failure": ["shortness of breath", "fatigue", "swelling in legs", "rapid heartbeat", "cough",
                      "weight gain", "nausea", "confusion", "weakness", "abdominal swelling",
                      "difficulty breathing when lying down", "wheezing", "loss of appetite"],
    "atherosclerosis": ["chest pain", "shortness of breath", "fatigue", "muscle weakness",
                        "high blood pressure", "leg pain when walking", "numbness", "difficulty speaking",
                        "drooping face", "severe headache"],
    "peripheral artery disease": ["leg pain when walking", "numbness in legs", "coldness in lower leg",
                                   "sores on feet", "hair loss on legs", "weak pulse in legs",
                                   "shiny skin on legs", "slow hair growth on legs", "erectile dysfunction"],
    "deep vein thrombosis": ["leg swelling", "leg pain", "warmth in leg", "redness on leg",
                              "shortness of breath", "chest pain", "coughing blood", "tenderness"],
    "atrial fibrillation": ["palpitations", "fatigue", "shortness of breath", "dizziness", "chest pain",
                             "weakness", "confusion", "fainting", "rapid heartbeat", "irregular pulse"],
    
    # Endocrine/Metabolic
    "diabetes": ["fatigue", "excessive thirst", "frequent urination", "blurred vision", "slow healing wounds",
                 "weight loss", "hunger", "dry skin", "tingling in hands", "tingling in feet",
                 "dark skin patches", "frequent infections", "irritability", "nausea", "dizziness",
                 "dry mouth", "itchy skin", "numbness in feet", "yeast infections", "bladder infections"],
    "thyroid": ["fatigue", "weight gain", "weight loss", "hair loss", "dry skin", "constipation",
                "anxiety", "depression", "irregular heartbeat", "muscle weakness", "tremors",
                "heat intolerance", "cold intolerance", "brain fog", "puffy face", "swollen neck",
                "irregular periods", "insomnia", "sweating", "hoarse voice", "brittle nails"],
    "hypothyroidism": ["fatigue", "weight gain", "constipation", "dry skin", "hair loss", "cold intolerance",
                       "depression", "muscle weakness", "slow heart rate", "puffy face", "hoarse voice",
                       "brittle nails", "heavy periods", "brain fog", "joint pain", "muscle aches",
                       "impaired memory", "slow metabolism", "facial swelling", "thinning hair"],
    "hyperthyroidism": ["weight loss", "rapid heartbeat", "anxiety", "tremors", "heat intolerance",
                        "increased sweating", "insomnia", "frequent bowel movements", "thin skin",
                        "brittle hair", "muscle weakness", "irregular periods", "bulging eyes",
                        "nervousness", "mood swings", "goiter", "heart palpitations", "increased appetite"],
    "hashimoto": ["fatigue", "weight gain", "depression", "hair loss", "dry skin", "constipation",
                  "muscle aches", "joint pain", "cold intolerance", "brain fog", "puffy face",
                  "heavy periods", "slow heart rate", "hoarseness", "facial swelling"],
    "graves disease": ["anxiety", "weight loss", "rapid heartbeat", "tremors", "heat intolerance",
                       "sweating", "bulging eyes", "thick skin", "insomnia", "frequent bowel movements",
                       "muscle weakness", "irritability", "goiter", "graves ophthalmopathy"],
    "pcos": ["irregular periods", "acne", "weight gain", "hair growth on face", "hair loss",
             "dark skin patches", "ovarian cysts", "infertility", "mood swings", "depression",
             "fatigue", "difficulty losing weight", "pelvic pain", "heavy bleeding", "thinning hair",
             "oily skin", "dandruff", "skin tags", "headaches", "sleep apnea"],
    "prediabetes": ["fatigue", "excessive thirst", "frequent urination", "blurred vision",
                    "slow healing wounds", "dark skin patches", "hunger", "weight gain", "tingling",
                    "increased hunger", "weight loss", "frequent infections"],
    "metabolic syndrome": ["high blood pressure", "high blood sugar", "excess belly fat",
                           "abnormal cholesterol", "fatigue", "increased thirst", "frequent urination",
                           "weight gain", "insulin resistance", "apple shaped body"],
    "cushing syndrome": ["weight gain", "moon face", "buffalo hump", "thin skin", "acne",
                         "purple stretch marks", "muscle weakness", "fatigue", "high blood pressure",
                         "irregular periods", "depression", "easy bruising", "slow healing",
                         "headache", "back pain", "bone loss"],
    "addison disease": ["fatigue", "weight loss", "low blood pressure", "darkening skin", "salt cravings",
                        "nausea", "vomiting", "abdominal pain", "muscle weakness", "depression",
                        "irritability", "low blood sugar", "body hair loss", "fainting"],
    "hyperaldosteronism": ["high blood pressure", "muscle weakness", "frequent urination", "headache",
                           "fatigue", "muscle cramps", "numbness", "thirst", "low potassium"],
    "hypopituitarism": ["fatigue", "weight gain", "decreased libido", "infertility", "sensitivity to cold",
                        "dry skin", "constipation", "hair loss", "short stature in children",
                        "low blood pressure", "pale skin", "facial puffiness"],
    
    # Respiratory
    "asthma": ["wheezing", "shortness of breath", "chest tightness", "cough", "difficulty breathing",
               "fatigue", "anxiety", "rapid breathing", "trouble sleeping", "chest pain",
               "trouble speaking", "blue lips", "rapid heartbeat", "retractions"],
    "copd": ["shortness of breath", "wheezing", "chest tightness", "chronic cough", "fatigue",
             "frequent respiratory infections", "swelling in legs", "weight loss", "muscle weakness",
             "cyanosis", "mucus production", "morning cough", "barrel chest"],
    "pneumonia": ["cough", "fever", "chills", "shortness of breath", "chest pain", "fatigue",
                  "nausea", "vomiting", "diarrhea", "confusion in older adults", "sweating",
                  "rapid breathing", "rapid heartbeat", "low appetite", "sharp chest pain"],
    "bronchitis": ["cough", "mucus production", "fatigue", "shortness of breath", "fever", "chills",
                   "chest discomfort", "wheezing", "body aches", "sore throat", "nasal congestion"],
    "tuberculosis": ["cough", "chest pain", "weight loss", "fatigue", "fever", "night sweats",
                     "chills", "loss of appetite", "coughing blood", "shortness of breath",
                     "back pain", "swollen lymph nodes"],
    "sleep apnea": ["loud snoring", "gasping during sleep", "daytime sleepiness", "morning headache",
                    "dry mouth", "difficulty concentrating", "mood changes", "insomnia", "irritability",
                    "depression", "waking up gasping", "sore throat", "night sweats", "frequent urination at night"],
    "sinusitis": ["facial pain", "headache", "nasal congestion", "thick discharge", "postnasal drip",
                  "fatigue", "fever", "cough", "bad breath", "tooth pain", "reduced sense of smell",
                  "ear pressure", "facial tenderness", "sore throat"],
    "allergies": ["sneezing", "runny nose", "itchy eyes", "watery eyes", "nasal congestion", "cough",
                  "fatigue", "headache", "skin rash", "hives", "itching", "swelling", "sore throat",
                  "postnasal drip", "dark circles under eyes", "puffy eyes"],
    "pulmonary fibrosis": ["shortness of breath", "dry cough", "fatigue", "weight loss", "muscle aches",
                           "joint pain", "clubbing of fingers", "shallow breathing", "weakness"],
    "pulmonary embolism": ["shortness of breath", "chest pain", "cough", "coughing blood", "leg swelling",
                           "leg pain", "clammy skin", "rapid heartbeat", "lightheadedness", "fever"],
    
    # Gastrointestinal
    "gerd": ["heartburn", "chest pain", "difficulty swallowing", "regurgitation", "chronic cough",
             "sore throat", "hoarseness", "nausea", "bloating", "bad breath", "wheezing",
             "tooth erosion", "lump in throat", "bitter taste", "burning sensation"],
    "ibs": ["abdominal pain", "bloating", "diarrhea", "constipation", "gas", "mucus in stool",
            "fatigue", "nausea", "back pain", "headache", "anxiety", "depression", "cramping",
            "urgent bowel movement", "incomplete evacuation"],
    "crohn disease": ["diarrhea", "abdominal pain", "weight loss", "fatigue", "reduced appetite",
                      "mouth sores", "anal pain", "skin rashes", "joint pain", "eye inflammation",
                      "fever", "nausea", "blood in stool", "abdominal cramps", "fistula"],
    "ulcerative colitis": ["diarrhea", "blood in stool", "abdominal pain", "fatigue", "weight loss",
                           "fever", "rectal pain", "urgency to defecate", "joint pain", "skin rashes",
                           "mouth sores", "cramping", "dehydration", "anemia"],
    "celiac disease": ["diarrhea", "bloating", "fatigue", "weight loss", "anemia", "constipation",
                       "abdominal pain", "nausea", "depression", "joint pain", "skin rash",
                       "mouth ulcers", "brain fog", "gas", "lactose intolerance"],
    "gastritis": ["abdominal pain", "nausea", "vomiting", "bloating", "loss of appetite", "indigestion",
                  "black stools", "hiccups", "burning sensation in stomach", "fullness after eating",
                  "stomach upset", "loss of appetite"],
    "peptic ulcer": ["burning stomach pain", "bloating", "nausea", "vomiting", "heartburn",
                     "loss of appetite", "weight loss", "dark stools", "vomiting blood", "chest pain",
                     "feeling of fullness", "intestinal bleeding"],
    "gallstones": ["abdominal pain", "nausea", "vomiting", "fever", "jaundice", "clay colored stools",
                   "dark urine", "bloating", "indigestion", "chest pain", "back pain",
                   "right shoulder pain", "intolerance to fatty foods"],
    "pancreatitis": ["upper abdominal pain", "nausea", "vomiting", "fever", "rapid pulse", "weight loss",
                     "oily stools", "jaundice", "back pain", "tenderness", "swollen abdomen"],
    "fatty liver": ["fatigue", "abdominal discomfort", "weight loss", "weakness", "jaundice",
                    "swollen abdomen", "confusion", "easy bruising", "enlarged liver", "loss of appetite"],
    "cirrhosis": ["fatigue", "jaundice", "swelling in legs", "abdominal swelling", "weight loss",
                  "nausea", "loss of appetite", "easy bruising", "confusion", "itchy skin",
                  "dark urine", "pale stools", "spider veins", "red palms", "gynecomastia"],
    "hepatitis": ["fatigue", "jaundice", "abdominal pain", "nausea", "vomiting", "loss of appetite",
                  "dark urine", "joint pain", "fever", "pale stools", "muscle pain", "clay colored stools"],
    "diverticulitis": ["abdominal pain", "fever", "nausea", "vomiting", "constipation", "diarrhea",
                       "bloating", "blood in stool", "loss of appetite", "tenderness", "chills"],
    "hernia": ["bulge in abdomen", "groin pain", "heaviness", "burning sensation", "discomfort when bending",
               "chest pain", "difficulty swallowing", "heartburn", "regurgitation", "aching",
               "sharp pain", "weakness", "pressure"],
    "hemorrhoids": ["rectal bleeding", "anal itching", "anal pain", "swelling around anus",
                    "lump near anus", "discomfort when sitting", "pain during bowel movements",
                    "mucus discharge", "fecal leakage"],
    "lactose intolerance": ["bloating", "diarrhea", "gas", "abdominal pain", "nausea",
                            "stomach rumbling", "vomiting", "cramps", "stomach cramps"],
    "sibo": ["bloating", "diarrhea", "constipation", "abdominal pain", "gas", "fatigue",
             "brain fog", "nausea", "weight loss", "nutritional deficiencies", "stomach cramps"],
    "acid reflux": ["heartburn", "regurgitation", "chest pain", "difficulty swallowing", "chronic cough",
                    "sore throat", "hoarseness", "bloating", "nausea", "bitter taste",
                    "burning in throat", "wheezing"],
    "gastroparesis": ["nausea", "vomiting", "bloating", "early satiety", "abdominal pain", "weight loss",
                      "heartburn", "fluctuating blood sugar", "poor appetite", "abdominal distension"],
    
    # Neurological
    "migraine": ["headache", "nausea", "vomiting", "light sensitivity", "sound sensitivity",
                 "visual disturbances", "dizziness", "fatigue", "numbness", "tingling",
                 "difficulty speaking", "mood changes", "aura", "neck pain", "throbbing pain",
                 "one sided pain", "blurred vision", "blind spots", "flashing lights"],
    "tension headache": ["headache", "neck pain", "shoulder pain", "scalp tenderness", "fatigue",
                         "difficulty concentrating", "irritability", "tightness", "pressure",
                         "band like pain", "dull ache", "mild to moderate pain"],
    "cluster headache": ["severe headache", "eye pain", "tearing", "runny nose", "eyelid drooping",
                         "facial sweating", "restlessness", "light sensitivity", "red eye",
                         "congestion", "ptosis", "one sided pain"],
    "epilepsy": ["seizures", "loss of consciousness", "confusion", "staring spells",
                 "uncontrollable jerking", "anxiety", "depression", "memory problems", "headache",
                 "fainting", "tingling", "aura", "tongue biting", "loss of bladder control"],
    "multiple sclerosis": ["fatigue", "numbness", "tingling", "muscle weakness", "vision problems",
                           "dizziness", "balance problems", "bladder problems", "cognitive changes",
                           "depression", "pain", "muscle spasms", "heat sensitivity", "tremor",
                           "sexual dysfunction", "walking difficulties", "speech problems"],
    "parkinson disease": ["tremor", "slow movement", "rigid muscles", "balance problems", "speech changes",
                          "writing changes", "constipation", "depression", "fatigue", "sleep problems",
                          "loss of smell", "masked face", "stooped posture", "soft voice",
                          "freezing of gait", "micrographia", "drooling"],
    "alzheimer disease": ["memory loss", "confusion", "difficulty concentrating", "mood changes",
                          "withdrawal from activities", "difficulty speaking", "difficulty swallowing",
                          "wandering", "personality changes", "misplacing things", "poor judgment",
                          "problems with words", "getting lost"],
    "dementia": ["memory loss", "confusion", "difficulty communicating", "personality changes",
                 "depression", "anxiety", "agitation", "difficulty with coordination", "apathy",
                 "reasoning problems", "visual perception issues", "language problems"],
    "neuropathy": ["numbness", "tingling", "burning pain", "sharp pain", "muscle weakness",
                   "coordination problems", "sensitivity to touch", "pain when walking",
                   "freezing pain", "jabbing pain", "pins and needles", "loss of sensation"],
    "sciatica": ["lower back pain", "leg pain", "numbness in leg", "tingling in leg", "muscle weakness",
                 "difficulty moving leg", "burning sensation", "hip pain", "buttock pain",
                 "shooting pain", "worsening with movement", "coughing pain"],
    "herniated disc": ["back pain", "leg pain", "numbness", "tingling", "muscle weakness",
                       "arm pain", "neck pain", "difficulty walking", "coughing pain", "sneezing pain"],
    "spinal stenosis": ["back pain", "leg pain", "numbness", "tingling", "muscle weakness",
                        "balance problems", "neck pain", "bladder problems", "cramping",
                        "difficulty standing", "relief when sitting", "claudication"],
    "trigeminal neuralgia": ["facial pain", "sharp pain in face", "burning sensation", "pain when chewing",
                             "pain when talking", "pain when touching face", "electric shock sensation",
                             "trigger zones", "episodes of pain"],
    "bell palsy": ["facial drooping", "drooling", "eye problems", "facial weakness", "drooping mouth",
                   "difficulty closing eye", "headache", "loss of taste", "dry eye", "facial twitching",
                   "increased sensitivity to sound"],
    "guillain barre": ["tingling", "muscle weakness", "difficulty walking", "difficulty breathing",
                       "blood pressure changes", "heart rate changes", "difficulty swallowing",
                       "severe pain", "cramps", "loss of reflexes", "paralysis"],
    "myasthenia gravis": ["muscle weakness", "drooping eyelids", "double vision", "difficulty swallowing",
                          "difficulty speaking", "facial weakness", "weakness in arms", "weakness in legs",
                          "difficulty breathing", "difficulty chewing", "hoarse voice"],
    "stroke": ["face drooping", "arm weakness", "speech difficulty", "confusion", "vision problems",
               "dizziness", "severe headache", "difficulty walking", "numbness on one side",
               "trouble understanding", "loss of balance", "sudden numbness"],
    "tia": ["temporary weakness", "temporary numbness", "difficulty speaking", "vision problems",
            "dizziness", "confusion", "balance problems", "temporary paralysis", "slurred speech"],
    "encephalitis": ["headache", "fever", "confusion", "seizures", "fatigue", "nausea", "vomiting",
                     "stiff neck", "sensitivity to light", "hallucinations", "memory problems",
                     "personality changes", "loss of consciousness"],
    "meningitis": ["headache", "fever", "stiff neck", "nausea", "vomiting", "light sensitivity",
                   "confusion", "seizures", "rash", "sleepiness", "lack of appetite", "irritability"],
    
    # Mental Health
    "depression": ["sadness", "fatigue", "sleep problems", "appetite changes", "weight changes",
                   "difficulty concentrating", "loss of interest", "feelings of guilt", "irritability",
                   "anxiety", "physical aches", "brain fog", "headache", "digestive problems",
                   "hopelessness", "worthlessness", "social withdrawal", "suicidal thoughts"],
    "anxiety": ["excessive worry", "restlessness", "fatigue", "difficulty concentrating", "irritability",
                "muscle tension", "sleep problems", "rapid heartbeat", "sweating", "trembling",
                "nausea", "dizziness", "shortness of breath", "chest pain", "headache", "dry mouth",
                "nervousness", "sense of doom", "panic", "fear"],
    "bipolar disorder": ["mood swings", "euphoria", "irritability", "depression", "fatigue", "insomnia",
                         "racing thoughts", "poor decision making", "loss of interest", "weight changes",
                         "difficulty concentrating", "high energy", "low energy", "impulsivity",
                         "grandiosity", "rapid speech"],
    "ptsd": ["flashbacks", "nightmares", "anxiety", "depression", "insomnia", "irritability",
             "avoidance", "emotional numbness", "hypervigilance", "difficulty concentrating",
             "memory problems", "guilt", "shame", "startle response", "angry outbursts"],
    "ocd": ["obsessive thoughts", "compulsive behaviors", "anxiety", "fear", "distress",
            "repetitive actions", "hoarding", "need for symmetry", "intrusive thoughts",
            "checking behaviors", "counting", "cleaning", "ordering"],
    "panic disorder": ["panic attacks", "rapid heartbeat", "sweating", "trembling", "shortness of breath",
                       "chest pain", "nausea", "dizziness", "fear of dying", "fear of losing control",
                       "chills", "hot flashes", "tingling", "derealization", "depersonalization"],
    "social anxiety": ["fear of judgment", "blushing", "sweating", "trembling", "nausea",
                       "difficulty speaking", "avoiding social situations", "rapid heartbeat",
                       "dizziness", "muscle tension", "self consciousness", "eye contact difficulty"],
    "gad": ["excessive worry", "restlessness", "fatigue", "difficulty concentrating", "irritability",
            "muscle tension", "sleep problems", "headache", "nausea", "diarrhea", "frequent urination",
            "twitching", "sweating", "trembling"],
    "schizophrenia": ["hallucinations", "delusions", "disorganized thinking", "social withdrawal",
                      "lack of emotion", "difficulty concentrating", "difficulty sleeping", "agitation",
                      "apathy", "reduced speech", "poor hygiene", "catatonia"],
    "adhd": ["difficulty concentrating", "hyperactivity", "impulsivity", "forgetfulness", "disorganization",
             "restlessness", "difficulty sitting still", "interrupting others", "mood swings",
             "anxiety", "fatigue", "time blindness", "procrastination", "losing things"],
    "insomnia": ["difficulty falling asleep", "difficulty staying asleep", "waking too early",
                 "daytime fatigue", "irritability", "difficulty concentrating", "anxiety",
                 "depression", "headache", "mood changes", "poor performance"],
    "eating disorder": ["restricted eating", "binge eating", "purging", "fear of weight gain",
                        "distorted body image", "fatigue", "dizziness", "constipation", "hair loss",
                        "irregular periods", "cold intolerance", "dehydration", "electrolyte imbalance"],
    
    # Autoimmune
    "lupus": ["fatigue", "joint pain", "facial rash", "skin lesions", "fever", "chest pain",
              "shortness of breath", "dry eyes", "headache", "memory problems", "hair loss",
              "kidney problems", "sun sensitivity", "swollen joints", "raynaud phenomenon"],
    "rheumatoid arthritis": ["joint pain", "joint swelling", "joint stiffness", "fatigue", "fever",
                             "weight loss", "muscle weakness", "anemia", "dry eyes", "dry mouth",
                             "nodules under skin", "morning stiffness", "symmetrical joint pain"],
    "scleroderma": ["skin thickening", "raynaud phenomenon", "joint pain", "heartburn",
                    "difficulty swallowing", "shortness of breath", "fatigue", "muscle weakness",
                    "dry cough", "tight skin", "calcium deposits", "telangiectasia"],
    "sjogren syndrome": ["dry eyes", "dry mouth", "fatigue", "joint pain", "muscle pain", "dry skin",
                         "vaginal dryness", "persistent cough", "difficulty swallowing", "swollen glands",
                         "hoarseness", "dry throat", "tooth decay"],
    "psoriasis": ["red skin patches", "silvery scales", "dry skin", "itching", "joint pain",
                  "thickened nails", "pitted nails", "nail crumbling", "burning sensation",
                  "cracked skin", "scaling", "plaques"],
    "psoriatic arthritis": ["joint pain", "joint swelling", "joint stiffness", "fatigue", "nail changes",
                            "eye inflammation", "foot pain", "lower back pain", "swollen fingers",
                            "swollen toes", "reduced range of motion", "tendinitis"],
    "vasculitis": ["fever", "fatigue", "weight loss", "muscle pain", "joint pain", "nerve problems",
                   "skin rash", "kidney problems", "lung problems", "eye inflammation", "night sweats",
                   "numbness", "weakness"],
    "ankylosing spondylitis": ["back pain", "neck pain", "stiffness", "fatigue", "eye inflammation",
                               "difficulty breathing", "abdominal pain", "skin rash", "weight loss",
                               "reduced flexibility", "stooped posture", "hip pain"],
    "myositis": ["muscle weakness", "muscle pain", "fatigue", "difficulty swallowing", "difficulty breathing",
                 "skin rash", "joint pain", "weight loss", "difficulty climbing stairs",
                 "difficulty lifting arms", "falls"],
    "inflammatory bowel disease": ["diarrhea", "abdominal pain", "weight loss", "fatigue", "blood in stool",
                                   "reduced appetite", "fever", "joint pain", "skin rashes",
                                   "eye inflammation", "cramping", "urgency"],
    
    # Kidney & Urinary
    "kidney disease": ["fatigue", "swelling in legs", "shortness of breath", "nausea", "confusion",
                       "chest pain", "weakness", "itchy skin", "muscle cramps", "changes in urination",
                       "foamy urine", "blood in urine", "high blood pressure", "loss of appetite",
                       "dry skin", "sleep problems", "metallic taste"],
    "kidney stones": ["severe pain", "nausea", "vomiting", "blood in urine", "frequent urination",
                      "painful urination", "fever", "chills", "cloudy urine", "bad smelling urine",
                      "flank pain", "groin pain", "waves of pain"],
    "uti": ["burning urination", "frequent urination", "urgent urination", "cloudy urine", "blood in urine",
            "pelvic pain", "strong smelling urine", "fever", "back pain", "nausea", "bladder pressure",
            "urine leakage", "confusion in elderly"],
    "bladder infection": ["burning urination", "frequent urination", "urgent urination", "pelvic pain",
                          "cloudy urine", "blood in urine", "low grade fever", "bladder pressure",
                          "lower abdominal pain", "strong smelling urine"],
    "kidney infection": ["back pain", "fever", "chills", "nausea", "vomiting", "frequent urination",
                         "painful urination", "blood in urine", "cloudy urine", "fatigue", "flank pain"],
    "interstitial cystitis": ["pelvic pain", "bladder pressure", "bladder pain", "frequent urination",
                              "urgent urination", "pain during sex", "chronic pain", "discomfort",
                              "pain relieving after urination", "waking at night to urinate"],
    "proteinuria": ["foamy urine", "swelling in hands", "swelling in feet", "swelling in face",
                    "fatigue", "weight gain", "high blood pressure", "puffy eyes"],
    "incontinence": ["urine leakage", "frequent urination", "urgent urination", "nighttime urination",
                     "inability to empty bladder", "bedwetting", "dribbling", "overflow incontinence"],
    "prostatitis": ["pelvic pain", "painful urination", "frequent urination", "urgent urination",
                    "pain during ejaculation", "flu like symptoms", "lower back pain", "blood in urine",
                    "testicular pain", "rectal pain", "erectile dysfunction"],
    "bph": ["frequent urination", "urgent urination", "difficulty starting urination", "weak urine stream",
            "incomplete bladder emptying", "nighttime urination", "urinary retention", "dribbling",
            "straining to urinate", "stopping and starting"],
    
    # Liver
    "liver disease": ["fatigue", "jaundice", "abdominal pain", "swelling", "weight loss", "nausea",
                      "loss of appetite", "easy bruising", "dark urine", "pale stools", "itchy skin",
                      "confusion", "spider veins", "red palms", "gynecomastia"],
    "liver failure": ["jaundice", "confusion", "swelling", "nausea", "fatigue", "easy bleeding",
                      "sleepiness", "disorientation", "coma", "musty breath odor", "tremor",
                      "difficulty speaking", "ascites", "encephalopathy"],
    "hemochromatosis": ["joint pain", "fatigue", "abdominal pain", "weakness", "diabetes",
                        "liver problems", "heart problems", "skin discoloration", "hair loss",
                        "sexual dysfunction", "bronze skin", "memory fog"],
    
    # Cancer
    "cancer": ["fatigue", "weight loss", "pain", "fever", "night sweats", "loss of appetite",
               "swelling", "cough", "bleeding", "skin changes", "headache", "nausea", "weakness",
               "lumps", "changes in bowel habits", "difficulty swallowing"],
    "breast cancer": ["breast lump", "breast pain", "nipple discharge", "nipple inversion",
                      "breast skin changes", "swollen lymph nodes", "breast swelling", "skin dimpling",
                      "redness", "breast thickening", "nipple crusting", "breast asymmetry"],
    "lung cancer": ["cough", "coughing blood", "chest pain", "shortness of breath", "hoarseness",
                    "weight loss", "bone pain", "headache", "fatigue", "wheezing", "recurrent infections",
                    "shoulder pain", "facial swelling", "finger clubbing"],
    "colon cancer": ["blood in stool", "diarrhea", "constipation", "abdominal pain", "fatigue",
                     "weight loss", "narrow stools", "cramping", "bloating", "bowel habit changes",
                     "feeling of incomplete evacuation", "rectal bleeding"],
    "prostate cancer": ["frequent urination", "difficulty urinating", "blood in urine", "blood in semen",
                        "bone pain", "pelvic pain", "erectile dysfunction", "weight loss", "weak urine flow",
                        "urinary urgency", "painful ejaculation", "leg swelling"],
    "skin cancer": ["new mole", "changing mole", "sore that does not heal", "itchy skin", "bleeding sore",
                    "asymmetric mole", "irregular border mole", "multi colored mole", "waxy bump",
                    "scar like lesion", "dark lesions", "red nodules"],
    "leukemia": ["fatigue", "frequent infections", "weight loss", "swollen lymph nodes", "bleeding",
                 "bruising", "fever", "night sweats", "bone pain", "pale skin", "shortness of breath",
                 "tiny red spots", "enlarged spleen", "enlarged liver"],
    "lymphoma": ["swollen lymph nodes", "fatigue", "fever", "night sweats", "weight loss", "itching",
                 "chest pain", "cough", "shortness of breath", "abdominal pain", "alcohol pain",
                 "swollen abdomen", "nighttime sweating"],
    "ovarian cancer": ["bloating", "pelvic pain", "feeling full quickly", "urinary urgency", "fatigue",
                       "back pain", "menstrual changes", "weight loss", "constipation", "abdominal swelling",
                       "loss of appetite", "indigestion"],
    "pancreatic cancer": ["abdominal pain", "jaundice", "weight loss", "loss of appetite", "depression",
                          "blood clots", "diabetes", "nausea", "vomiting", "new onset diabetes",
                          "back pain", "fatty stools", "enlarged gallbladder"],
    "stomach cancer": ["stomach pain", "nausea", "vomiting", "weight loss", "loss of appetite",
                       "bloating", "heartburn", "blood in stool", "fatigue", "difficulty swallowing",
                       "feeling full after small meals", "indigestion"],
    "brain tumor": ["headache", "seizures", "vision problems", "hearing problems", "balance problems",
                    "personality changes", "memory problems", "nausea", "vomiting", "confusion",
                    "weakness", "speech problems", "numbness", "behavioral changes"],
    "bladder cancer": ["blood in urine", "frequent urination", "painful urination", "back pain",
                       "pelvic pain", "urinary urgency", "inability to urinate", "recurrent infections"],
    "thyroid cancer": ["lump in neck", "swollen lymph nodes", "neck pain", "voice changes",
                       "difficulty swallowing", "cough", "throat pain", "hoarseness", "neck swelling"],
    "kidney cancer": ["blood in urine", "back pain", "weight loss", "fatigue", "fever", "swelling in legs",
                      "anemia", "high blood pressure", "mass in abdomen", "night sweats"],
    
    # Infectious Diseases
    "covid": ["fever", "cough", "shortness of breath", "fatigue", "muscle aches", "headache",
              "loss of taste", "loss of smell", "sore throat", "congestion", "nausea", "diarrhea",
              "chest pain", "confusion", "chills", "pink eye", "skin rash"],
    "flu": ["fever", "chills", "muscle aches", "cough", "congestion", "runny nose", "headache",
            "fatigue", "sore throat", "nausea", "vomiting", "diarrhea", "sweats", "weakness"],
    "mono": ["fatigue", "fever", "sore throat", "swollen lymph nodes", "swollen tonsils", "headache",
             "skin rash", "weakness", "night sweats", "abdominal pain", "enlarged spleen",
             "swollen liver", "loss of appetite"],
    "lyme disease": ["bullseye rash", "fever", "chills", "fatigue", "joint pain", "muscle pain",
                     "headache", "swollen lymph nodes", "irregular heartbeat", "facial palsy",
                     "nerve pain", "neck stiffness", "memory problems", "heart palpitations"],
    "shingles": ["painful rash", "burning sensation", "tingling", "itching", "fever", "headache",
                 "fatigue", "sensitivity to touch", "fluid filled blisters", "numbness",
                 "one sided rash", "sensitivity to light"],
    "chickenpox": ["itchy rash", "fever", "fatigue", "headache", "loss of appetite", "fluid filled blisters",
                   "body aches", "sore throat", "malaise"],
    "measles": ["fever", "cough", "runny nose", "sore throat", "red eyes", "skin rash",
                "white spots in mouth", "muscle pain", "light sensitivity", "koplik spots"],
    "mumps": ["swollen salivary glands", "fever", "headache", "muscle aches", "fatigue",
              "loss of appetite", "pain when chewing", "swollen testicles", "swollen ovaries",
              "stiff neck", "nausea"],
    "hiv": ["fever", "fatigue", "swollen lymph nodes", "sore throat", "rash", "muscle pain",
            "joint pain", "night sweats", "weight loss", "frequent infections", "diarrhea",
            "oral thrush", "pneumonia", "memory problems"],
    "h pylori": ["abdominal pain", "bloating", "nausea", "loss of appetite", "weight loss",
                 "excessive burping", "heartburn", "dark stools", "vomiting blood"],
    "strep throat": ["sore throat", "fever", "swollen tonsils", "swollen lymph nodes", "headache",
                     "nausea", "vomiting", "rash", "difficulty swallowing", "white patches on tonsils",
                     "tiny red spots", "body aches"],
    "staph infection": ["skin rash", "boils", "abscess", "fever", "pain", "swelling", "warmth",
                        "redness", "drainage", "muscle aches", "impetigo", "cellulitis"],
    "yeast infection": ["itching", "burning", "discharge", "pain during sex", "painful urination",
                        "redness", "swelling", "rash", "soreness", "cottage cheese discharge"],
    "bacterial vaginosis": ["vaginal discharge", "fishy odor", "itching", "burning during urination",
                            "vaginal irritation", "gray discharge", "thin discharge"],
    
    # Nutritional Deficiencies
    "vitamin d deficiency": ["fatigue", "bone pain", "muscle weakness", "mood changes", "hair loss",
                             "frequent infections", "slow wound healing", "depression", "back pain",
                             "impaired wound healing", "muscle pain", "bone loss", "tingling"],
    "vitamin b12 deficiency": ["fatigue", "weakness", "anemia", "nerve problems", "memory problems",
                               "depression", "confusion", "balance problems", "sore tongue", "constipation",
                               "weight loss", "numbness", "tingling", "pale skin", "shortness of breath",
                               "heart palpitations", "mouth ulcers"],
    "iron deficiency": ["fatigue", "weakness", "dizziness", "headache", "pale skin", "shortness of breath",
                        "cold hands", "cold feet", "brittle nails", "hair loss", "rapid heartbeat",
                        "restless legs", "cravings for ice", "tongue swelling", "chest pain",
                        "poor appetite", "spoon nails"],
    "magnesium deficiency": ["muscle cramps", "fatigue", "muscle weakness", "irregular heartbeat",
                             "nausea", "loss of appetite", "tingling", "numbness", "personality changes",
                             "seizures", "abnormal eye movements", "tremor", "insomnia"],
    "potassium deficiency": ["fatigue", "muscle weakness", "muscle cramps", "irregular heartbeat",
                             "constipation", "tingling", "numbness", "palpitations", "difficulty breathing",
                             "muscle spasms", "abdominal cramping", "heart arrhythmias"],
    "calcium deficiency": ["muscle cramps", "dry skin", "brittle nails", "coarse hair", "confusion",
                           "memory problems", "depression", "tooth decay", "bone fractures", "weak bones",
                           "tingling lips", "numbness in fingers", "weak nails"],
    "zinc deficiency": ["hair loss", "diarrhea", "loss of appetite", "slow wound healing",
                        "decreased immunity", "weight loss", "loss of taste", "loss of smell",
                        "skin lesions", "night blindness", "acne", "delayed wound healing"],
    "folate deficiency": ["fatigue", "weakness", "headache", "pale skin", "shortness of breath",
                          "irritability", "difficulty concentrating", "heart palpitations", "mouth sores",
                          "gray hair", "tongue swelling", "growth problems", "megaloblastic anemia"],
    "vitamin c deficiency": ["fatigue", "bleeding gums", "joint pain", "bruising", "dry skin",
                             "slow wound healing", "weakness", "swollen gums", "hair loss", "anemia",
                             "spotted skin", "corkscrew hairs"],
    
    # Women's Health
    "endometriosis": ["pelvic pain", "painful periods", "pain during sex", "pain with bowel movements",
                      "excessive bleeding", "infertility", "fatigue", "bloating", "nausea",
                      "constipation", "diarrhea", "lower back pain", "leg pain", "spotting"],
    "fibroids": ["heavy periods", "prolonged periods", "pelvic pressure", "frequent urination",
                 "constipation", "back pain", "leg pain", "infertility", "pregnancy complications",
                 "pelvic pain", "abdominal swelling", "bladder pressure"],
    "ovarian cyst": ["pelvic pain", "bloating", "painful periods", "pain during sex", "frequent urination",
                     "weight gain", "nausea", "breast tenderness", "irregular periods", "abdominal fullness",
                     "pain during bowel movements", "lower back pain"],
    "pms": ["mood swings", "bloating", "breast tenderness", "fatigue", "irritability", "food cravings",
            "depression", "anxiety", "headache", "acne", "joint pain", "sleep problems",
            "constipation", "diarrhea", "appetite changes"],
    "pmdd": ["severe mood swings", "depression", "anxiety", "irritability", "fatigue",
             "difficulty concentrating", "sleep problems", "bloating", "breast tenderness",
             "joint pain", "headache", "appetite changes", "panic attacks"],
    "menopause": ["hot flashes", "night sweats", "irregular periods", "vaginal dryness", "mood swings",
                  "fatigue", "sleep problems", "weight gain", "hair loss", "dry skin", "memory problems",
                  "joint pain", "chills", "weight gain", "thinning hair", "breast tenderness"],
    "perimenopause": ["irregular periods", "hot flashes", "night sweats", "mood swings", "sleep problems",
                      "vaginal dryness", "weight gain", "fatigue", "brain fog", "headache",
                      "joint pain", "breast tenderness", "decreased libido"],
    "pregnancy": ["nausea", "fatigue", "missed period", "breast tenderness", "frequent urination",
                  "food cravings", "mood swings", "headache", "back pain", "constipation",
                  "swelling", "heartburn", "morning sickness", "spotting", "cramping"],
    "ectopic pregnancy": ["abdominal pain", "shoulder pain", "vaginal bleeding", "weakness",
                          "dizziness", "fainting", "rectal pressure", "pelvic pain", "sharp pain"],
    "preeclampsia": ["high blood pressure", "protein in urine", "severe headache", "vision changes",
                     "upper abdominal pain", "nausea", "vomiting", "swelling", "shortness of breath",
                     "decreased urine output", "blurred vision", "light sensitivity"],
    "postpartum depression": ["depression", "anxiety", "fatigue", "sleep problems", "irritability",
                              "difficulty bonding", "mood swings", "crying spells", "appetite changes",
                              "feelings of guilt", "hopelessness", "intrusive thoughts"],
    
    # Men's Health
    "low testosterone": ["fatigue", "low libido", "erectile dysfunction", "muscle loss", "weight gain",
                         "hair loss", "mood swings", "depression", "difficulty concentrating",
                         "decreased bone mass", "sleep problems", "hot flashes", "gynecomastia",
                         "decreased body hair", "infertility"],
    "erectile dysfunction": ["difficulty getting erection", "difficulty keeping erection",
                             "reduced sexual desire", "anxiety", "depression", "low self esteem",
                             "relationship problems", "stress", "performance anxiety"],
    
    # Musculoskeletal
    "arthritis": ["joint pain", "joint swelling", "joint stiffness", "reduced range of motion",
                  "redness around joint", "fatigue", "weakness", "warmth around joint", "tenderness",
                  "morning stiffness", "difficulty moving"],
    "osteoarthritis": ["joint pain", "joint stiffness", "joint swelling", "grating sensation",
                       "bone spurs", "reduced flexibility", "tenderness", "clicking or popping sounds",
                       "pain after movement", "morning stiffness", "bony enlargement"],
    "gout": ["severe joint pain", "joint swelling", "redness", "warmth", "limited range of motion",
             "fever", "kidney stones", "nighttime pain", "big toe pain", "tophus formation"],
    "fibromyalgia": ["widespread pain", "fatigue", "sleep problems", "brain fog", "headaches",
                     "depression", "anxiety", "irritable bowel", "dry eyes", "numbness", "stiffness",
                     "sensitivity to temperature", "tender points", "memory problems", "irritable bladder"],
    "osteoporosis": ["bone fractures", "back pain", "loss of height", "stooped posture", "weak bones",
                     "wrist fractures", "hip fractures", "spinal fractures", "tooth loss",
                     "brittle nails", "receding gums"],
    "tendonitis": ["pain", "swelling", "tenderness", "weakness", "limited movement", "warmth",
                   "redness", "stiffness", "crackling sensation"],
    "bursitis": ["joint pain", "swelling", "warmth", "redness", "stiffness", "pain with movement",
                 "tenderness", "aching", "limited motion"],
    "carpal tunnel": ["numbness", "tingling", "hand weakness", "hand pain", "wrist pain",
                      "dropping things", "shock like sensations", "thumb weakness", "fingers tingling",
                      "nighttime symptoms", "clumsiness"],
    "tmj": ["jaw pain", "jaw clicking", "jaw locking", "headache", "ear pain", "facial pain",
            "difficulty chewing", "tooth pain", "neck pain", "jaw popping", "facial swelling"],
    "plantar fasciitis": ["heel pain", "foot pain", "arch pain", "stiffness", "swelling",
                          "pain after sitting", "pain in morning", "burning sensation",
                          "tight calf muscles", "difficulty walking"],
    "rotator cuff injury": ["shoulder pain", "arm weakness", "difficulty reaching", "crackling sensation",
                            "difficulty sleeping on side", "shoulder weakness", "clicking",
                            "limited range of motion", "shoulder stiffness"],
    "frozen shoulder": ["shoulder pain", "shoulder stiffness", "limited range of motion", "pain at night",
                        "difficulty dressing", "difficulty reaching", "shoulder tightness",
                        "inability to reach overhead", "progressive stiffness"],
    "lower back pain": ["back pain", "leg pain", "muscle spasms", "stiffness", "difficulty standing",
                        "difficulty walking", "pain when bending", "radiating pain", "sciatica",
                        "limited flexibility", "posture problems"],
    "neck pain": ["neck pain", "stiffness", "headache", "shoulder pain", "arm pain", "numbness",
                  "tingling", "muscle spasms", "limited motion", "crackling sounds", "torticollis"],
    "scoliosis": ["uneven shoulders", "uneven waist", "one hip higher", "back pain", "difficulty breathing",
                  "fatigue", "rib prominence", "leaning", "uneven hem line", "prominent shoulder blade"],
    "spondylolisthesis": ["lower back pain", "leg pain", "muscle spasms", "tight hamstrings",
                          "difficulty walking", "numbness", "tingling", "back stiffness",
                          "posture changes", "weakness in legs"],
    
    # Skin
    "eczema": ["itchy skin", "dry skin", "red rash", "thickened skin", "cracked skin", "swelling",
               "oozing", "skin discoloration", "blisters", "scaling", "dark circles", "inflammation"],
    "acne": ["pimples", "blackheads", "whiteheads", "cysts", "nodules", "scarring", "oily skin",
             "redness", "inflammation", "papules", "pustules", "comedones"],
    "rosacea": ["facial redness", "visible blood vessels", "pimples", "eye irritation", "swollen nose",
                "burning sensation", "skin thickening", "flushing", "dry skin", "bumps", "sensitivity"],
    "dermatitis": ["rash", "itching", "dry skin", "redness", "swelling", "blisters", "crusting",
                   "scaling", "oozing", "skin lesions", "weeping", "thickening"],
    "hives": ["raised welts", "itching", "redness", "swelling", "burning sensation", "angioedema",
              "skin rash", "welts", "blanching", "transient lesions"],
    "cellulitis": ["redness", "swelling", "warmth", "pain", "fever", "chills", "fatigue", "blisters",
                   "skin dimpling", "red streaks", "enlarged lymph nodes"],
    "vitiligo": ["white patches", "loss of skin color", "premature whitening of hair",
                 "loss of color in mouth", "loss of color in eyes", "patchy skin", "depigmentation"],
    "alopecia": ["hair loss", "patchy hair loss", "sudden hair loss", "scalp irritation",
                 "broken hairs", "bald spots", "thinning hair", "exclamation point hairs"],
    "skin infection": ["redness", "swelling", "warmth", "pain", "fever", "pus", "drainage",
                       "itching", "tenderness", "crusting", "blistering"],
    "contact dermatitis": ["red rash", "itching", "dry skin", "blisters", "burning sensation",
                           "swelling", "tenderness", "oozing", "crusting", "scaling"],
    "seborrheic dermatitis": ["dandruff", "scaly patches", "redness", "itching", "hair loss",
                              "yellow crust", "greasy skin", "scaling", "flaking", "eyebrow scaling"],
    
    # Eye
    "conjunctivitis": ["red eyes", "eye discharge", "itchy eyes", "watery eyes", "burning eyes",
                       "swollen eyelids", "light sensitivity", "crusty eyelashes", "gritty feeling",
                       "sticking of eyelids", "pink discoloration"],
    "glaucoma": ["eye pain", "headache", "blurred vision", "halos around lights", "eye redness",
                 "nausea", "vomiting", "vision loss", "eye pressure", "tunnel vision",
                 "peripheral vision loss", "sudden vision changes"],
    "cataracts": ["cloudy vision", "blurred vision", "light sensitivity", "difficulty seeing at night",
                  "fading colors", "double vision", "frequent prescription changes", "glare",
                  "halos around lights", "yellowing of vision"],
    "macular degeneration": ["blurred vision", "distorted vision", "dark spots in vision",
                             "difficulty reading", "difficulty recognizing faces", "need for brighter light",
                             "straight lines wavy", "central vision loss", "blank spots"],
    "dry eye": ["eye dryness", "eye irritation", "burning eyes", "watery eyes", "blurred vision",
                "eye fatigue", "light sensitivity", "difficulty wearing contacts", "stringy mucus",
                "eye redness", "gritty sensation"],
    "eye strain": ["eye fatigue", "blurred vision", "headache", "dry eyes", "watery eyes",
                   "neck pain", "shoulder pain", "difficulty concentrating", "sore eyes",
                   "burning sensation", "double vision"],
    "stye": ["eyelid swelling", "eyelid pain", "eyelid redness", "crusting", "tearing",
             "sensitivity to light", "pimple like bump", "tenderness", "itching"],
    "uveitis": ["eye redness", "eye pain", "light sensitivity", "blurred vision", "floaters",
                "decreased vision", "headache", "eye inflammation", "dark spots in vision"],
    "retinal detachment": ["floaters", "flashes of light", "shadow in vision", "blurred vision",
                           "curtain over vision", "peripheral vision loss", "sudden vision changes",
                           "dark curtain effect", "shadows in peripheral vision"],
    
    # Ear, Nose, Throat
    "tinnitus": ["ringing in ears", "buzzing in ears", "clicking in ears", "hissing in ears",
                 "humming in ears", "hearing loss", "dizziness", "roaring sound", "pulsing sound"],
    "hearing loss": ["difficulty hearing", "muffled hearing", "ringing in ears",
                     "difficulty understanding speech", "turning up volume", "social withdrawal",
                     "ear fullness", "asking to repeat", "misunderstanding words"],
    "vertigo": ["dizziness", "spinning sensation", "nausea", "vomiting", "balance problems",
                "headache", "sweating", "nystagmus", "motion sickness", "swaying sensation"],
    "meniere disease": ["vertigo", "hearing loss", "tinnitus", "ear fullness", "nausea",
                        "vomiting", "balance problems", "ear pressure", "drop attacks"],
    "ear infection": ["ear pain", "hearing loss", "ear discharge", "fever", "dizziness",
                      "itching in ear", "swelling", "trouble sleeping", "irritability",
                      "balance problems", "fluid drainage"],
    "sinus infection": ["facial pain", "headache", "nasal congestion", "thick discharge", "fever",
                        "fatigue", "cough", "bad breath", "tooth pain", "reduced sense of smell",
                        "ear pressure", "postnasal drip"],
    "tonsillitis": ["sore throat", "difficulty swallowing", "fever", "swollen tonsils",
                    "swollen lymph nodes", "white patches on tonsils", "headache", "bad breath",
                    "stomachache", "voice changes", "neck pain"],
    "laryngitis": ["hoarseness", "voice loss", "sore throat", "dry throat", "dry cough",
                   "throat tickling", "difficulty speaking", "throat pain", "cough"],
    "post nasal drip": ["sore throat", "cough", "difficulty swallowing", "bad breath", "nausea",
                        "throat clearing", "hoarseness", "irritation", "feeling of lump in throat"],
    "deviated septum": ["nasal congestion", "difficulty breathing", "nosebleeds", "facial pain",
                        "snoring", "sleep problems", "mouth breathing", "recurrent sinus infections",
                        "post nasal drip", "prefer sleeping on one side"],
    
    # Blood Disorders
    "leukemia": ["fatigue", "frequent infections", "weight loss", "swollen lymph nodes", "bleeding",
                 "bruising", "fever", "night sweats", "bone pain", "pale skin", "shortness of breath",
                 "tiny red spots", "enlarged spleen", "enlarged liver", "excessive sweating"],
    "lymphoma": ["swollen lymph nodes", "fatigue", "fever", "night sweats", "weight loss", "itching",
                 "chest pain", "cough", "shortness of breath", "abdominal pain", "alcohol pain",
                 "swollen abdomen", "nighttime sweating", "drenching sweats"],
    "thrombocytopenia": ["easy bruising", "bleeding gums", "blood in urine", "blood in stool",
                         "heavy periods", "petechiae", "prolonged bleeding", "nosebleeds",
                         "pinpoint red spots", "purpura", "blood blisters"],
    "hemophilia": ["excessive bleeding", "large bruises", "joint pain", "joint swelling",
                   "blood in urine", "blood in stool", "nosebleeds", "prolonged bleeding from cuts",
                   "deep bleeding", "internal bleeding", "bleeding after dental work"],
    "sickle cell": ["pain crisis", "fatigue", "jaundice", "swelling", "frequent infections",
                    "vision problems", "delayed growth", "stroke symptoms", "priapism",
                    "abdominal pain", "chest pain", "splenic sequestration"],
    "polycythemia": ["headache", "dizziness", "itching", "red skin", "fatigue", "blurred vision",
                     "sweating", "joint pain", "abdominal pain", "shortness of breath", "tingling",
                     "red face", "enlarged spleen", "gout"],
    "dvt": ["leg swelling", "leg pain", "warmth in leg", "redness on leg", "shortness of breath",
            "chest pain", "coughing blood", "tenderness", "cramping", "skin discoloration"],
    
    # Other Conditions
    "chronic fatigue syndrome": ["severe fatigue", "sleep problems", "memory problems",
                                 "concentration problems", "muscle pain", "joint pain", "headache",
                                 "sore throat", "tender lymph nodes", "dizziness", "heart palpitations",
                                 "post exertional fatigue", "unrefreshing sleep", "orthostatic intolerance"],
    "autoimmune disease": ["fatigue", "joint pain", "muscle pain", "fever", "skin rashes",
                           "weight changes", "hair loss", "digestive problems", "swollen glands",
                           "brain fog", "recurrent fever", "numbness", "tingling"],
    "raynaud disease": ["cold fingers", "cold toes", "color changes in fingers", "color changes in toes",
                        "numbness", "tingling", "pain in fingers", "pain in toes", "white fingers",
                        "blue fingers", "red fingers", "throbbing"],
    "restless leg syndrome": ["uncomfortable sensations", "urge to move legs", "worsening at night",
                              "difficulty sleeping", "daytime fatigue", "difficulty concentrating",
                              "creeping sensation", "twitching", "crawling feeling"],
    "narcolepsy": ["excessive daytime sleepiness", "sudden sleep attacks", "cataplexy", "sleep paralysis",
                   "hallucinations", "fragmented sleep", "automatic behaviors",
                   "disrupted nighttime sleep", "vivid dreams", "memory problems"],
    "costochondritis": ["chest pain", "rib pain", "pain when breathing", "pain when coughing",
                        "pain when moving", "tenderness", "swelling", "sharp chest pain",
                        "reproducible pain", "rib cage pain"],
    "interstitial lung disease": ["shortness of breath", "dry cough", "fatigue", "weight loss",
                                  "muscle pain", "joint pain", "clubbing of fingers",
                                  "difficulty breathing during exercise", "wheezing"],
    "pulmonary fibrosis": ["shortness of breath", "dry cough", "fatigue", "weight loss",
                           "muscle aches", "joint pain", "clubbing of fingers", "shallow breathing",
                           "weakness", "loss of appetite"],
    "sarcoidosis": ["fatigue", "fever", "weight loss", "cough", "shortness of breath", "skin rash",
                    "joint pain", "eye problems", "heart problems", "swollen lymph nodes",
                    "night sweats", "enlarged liver", "enlarged spleen"],
    "histamine intolerance": ["headache", "flushing", "hives", "diarrhea", "nausea", "abdominal pain",
                              "heart palpitations", "low blood pressure", "anxiety", "dizziness",
                              "nasal congestion", "sneezing", "difficulty breathing"],
    "mast cell activation syndrome": ["flushing", "hives", "diarrhea", "abdominal pain", "headache",
                                      "brain fog", "fatigue", "anxiety", "heart palpitations",
                                      "low blood pressure", "itching", "wheezing", "swelling"],
    "small fiber neuropathy": ["burning pain", "tingling", "numbness", "allodynia", "autonomic dysfunction",
                               "temperature sensitivity", "balance problems", "pins and needles",
                               "skin changes", "sweating abnormalities"],
    "dysautonomia": ["dizziness", "rapid heart rate", "fatigue", "brain fog", "headache", "nausea",
                     "exercise intolerance", "temperature intolerance", "sweating abnormalities",
                     "lightheadedness", "palpitations", "blurred vision", "gastroparesis"],
    "pots": ["rapid heart rate", "dizziness", "fatigue", "brain fog", "headache", "nausea",
             "exercise intolerance", "chest pain", "shortness of breath", "palpitations",
             "lightheadedness", "sweating abnormalities", "tremor"],
    "mcas": ["flushing", "hives", "itching", "diarrhea", "abdominal pain", "headache", "fatigue",
             "brain fog", "heart palpitations", "anxiety", "wheezing", "swelling", "low blood pressure"],
    "ehlers danlos": ["joint hypermobility", "stretchy skin", "easy bruising", "joint pain", "chronic pain",
                      "fatigue", "digestive problems", "dislocations", "popcorn scars", "fragile skin",
                      "atrophic scarring", "piezogenic papules", "mitral valve prolapse"],
    "long covid": ["fatigue", "brain fog", "shortness of breath", "chest pain", "heart palpitations",
                   "joint pain", "muscle pain", "headache", "sleep problems", "dizziness", "depression",
                   "anxiety", "loss of taste", "loss of smell", "persistent cough", "rapid heartbeat"],
}

# Comprehensive symptoms list
COMMON_SYMPTOMS = [
    "fatigue", "headache", "dizziness", "nausea", "chest pain", "shortness of breath",
    "abdominal pain", "back pain", "joint pain", "muscle pain", "numbness", "tingling",
    "weakness", "fever", "cough", "diarrhea", "constipation", "bloating", "gas",
    "heartburn", "insomnia", "anxiety", "depression", "hair loss", "weight gain",
    "weight loss", "swelling", "rash", "itching", "blurred vision", "ear pain",
    "sore throat", "runny nose", "nasal congestion", "sneezing", "wheezing",
    "palpitations", "irregular heartbeat", "high blood pressure", "low blood pressure",
    "excessive thirst", "frequent urination", "night sweats", "hot flashes", "chills",
    "loss of appetite", "vomiting", "acid reflux", "difficulty swallowing",
    "difficulty concentrating", "memory problems", "confusion", "drowsiness",
    "mood swings", "irritability", "restlessness", "tremors", "muscle cramps",
    "leg cramps", "foot pain", "heel pain", "knee pain", "hip pain", "shoulder pain",
    "neck pain", "wrist pain", "hand pain", "elbow pain", "arm pain", "leg pain",
    "lower back pain", "upper back pain", "pelvic pain", "groin pain", "breast pain",
    "jaw pain", "facial pain", "eye pain", "earache", "tooth pain", "throat pain",
    "dry skin", "acne", "pimples", "hives", "bruising", "bleeding",
    "blood in urine", "blood in stool", "nosebleeds", "bleeding gums",
    "heavy periods", "irregular periods", "missed period", "painful periods",
    "menstrual cramps", "vaginal dryness", "low libido", "erectile dysfunction",
    "dry eyes", "watery eyes", "red eyes", "itchy eyes", "swollen eyes", "puffy eyes",
    "eye strain", "floaters", "light sensitivity", "double vision", "vision loss",
    "hearing loss", "ringing in ears", "ear fullness", "vertigo", "lightheadedness",
    "fainting", "balance problems", "difficulty walking", "tremor", "muscle spasms",
    "muscle weakness", "muscle stiffness", "joint stiffness", "joint swelling",
    "bone pain", "frequent infections", "slow wound healing", "easy bruising",
    "poor circulation", "cold hands", "cold feet", "cold intolerance", "heat intolerance",
    "excessive sweating", "dry mouth", "painful urination", "difficulty urinating",
    "urinary incontinence", "cloudy urine", "dark urine", "jaundice", "pale skin",
    "mouth sores", "canker sores", "cold sores", "gum swelling", "bad breath",
    "dry cough", "chronic cough", "coughing blood", "hoarseness", "voice changes",
    "slurred speech", "neck swelling", "enlarged lymph nodes", "breast lumps",
    "nipple discharge", "breast tenderness", "brain fog", "daytime sleepiness",
    "snoring", "stomach pain", "stomach cramps", "indigestion", "appetite loss",
    "food cravings", "thirst", "dry throat", "throat tightness", "sinus pressure",
    "sinus headache", "itchy throat", "chest tightness", "rib pain",
    "side pain", "abdominal cramping", "stomach upset", "fast heartbeat",
    "slow heartbeat", "skipped heartbeat", "racing heart", "heart pounding",
    "chest pressure", "sharp chest pain", "burning chest pain", "crushing chest pain",
    "left arm pain", "right arm pain", "shoulder blade pain", "upper abdominal pain",
    "lower abdominal pain", "sharp abdominal pain", "cramping abdominal pain",
    "stomach burning", "stomach fullness", "early satiety", "feeling full quickly",
    "excessive hunger", "sugar cravings", "salt cravings", "carb cravings",
    "metallic taste", "bitter taste", "loss of taste", "loss of smell",
    "sensitivity to light", "sensitivity to sound", "sensitivity to smell",
    "sensitivity to touch", "sensitivity to temperature", "cold sensitivity",
    "heat sensitivity", "temperature intolerance", "night blindness",
    "halos around lights", "flashing lights", "blind spots", "tunnel vision",
    "peripheral vision loss", "central vision loss", "eye twitching", "eyelid twitching",
    "eye irritation", "gritty eyes", "foreign body sensation", "eye redness",
    "facial swelling", "lip swelling", "tongue swelling", "throat swelling",
    "skin tightening", "skin thickening", "skin thinning", "easy scarring",
    "stretch marks", "spider veins", "varicose veins", "broken capillaries",
    "nail changes", "nail pitting", "nail ridges", "nail discoloration",
    "muscle wasting", "muscle atrophy", "muscle tension", "muscle soreness",
    "cramps", "charley horse", "restless legs", "sleep starts",
    "sleep paralysis", "excessive daytime sleepiness", "exercise intolerance",
    "shortness of breath on exertion", "dizziness when standing", "lightheadedness",
    "morning stiffness", "nighttime pain", "morning headache", "evening fatigue",
    "afternoon slump", "post meal fatigue", "food coma", "energy crashes",
    "low stamina", "poor endurance", "breathlessness", "air hunger",
    "rapid breathing", "shallow breathing", "wheezing sound", "chest congestion",
    "phlegm", "mucus", "postnasal drip", "nasal discharge", "sinus pain",
    "facial pressure", "tooth sensitivity", "ear pressure", "popping ears",
    "clicking jaw", "jaw clenching", "teeth grinding", "bruxism",
    "burning tongue", "metallic taste in mouth", "bitter taste in mouth",
    "white tongue", "coated tongue", "fissured tongue", "smooth tongue",
    "enlarged tongue", "tongue pain", "tongue numbness", "tongue tingling",
    "gum recession", "gum bleeding", "loose teeth", "sensitive teeth",
    "dry lips", "cracked lips", "swollen lips", "chapped lips",
    "scalp itching", "scalp pain", "scalp tenderness", "scalp burning",
    "hair thinning", "hair breakage", "split ends", "oily hair", "dry hair",
    "excessive hair growth", "facial hair", "body hair", "unwanted hair",
    "skin tags", "moles", "skin bumps", "skin lumps", "cysts",
    "puffy face", "moon face", "swollen eyelids", "bags under eyes",
    "dark circles", "sunken eyes", "bulging eyes", "droopy eyelids",
    "yellow eyes", "bloodshot eyes", "pink eye", "eye discharge",
    "crusty eyes", "sticky eyes", "watery discharge", "thick discharge",
    "joint clicking", "joint popping", "joint grinding", "joint locking",
    "limited mobility", "reduced flexibility", "stiff joints", "swollen joints",
    "warm joints", "red joints", "tender joints", "painful joints",
    "muscle knots", "trigger points", "myofascial pain", "muscle tightness",
    "muscle twitching", "fasciculations", "muscle jerks", "muscle spasms",
    "hand tremor", "head tremor", "voice tremor", "internal tremor",
    "resting tremor", "action tremor", "intention tremor", "postural tremor",
    "rigidity", "stiffness", "bradykinesia", "slowness of movement",
    "freezing", "gait problems", "shuffling walk", "small steps",
    "balance issues", "falling", "stumbling", "tripping",
    "dizzy spells", "room spinning", "vertigo attacks", "motion sickness",
    "car sickness", "sea sickness", "nausea after eating", "nausea in morning",
    "nausea at night", "nausea without vomiting", "dry heaves", "retching",
    "vomiting blood", "coffee ground vomit", "bile vomiting", "projectile vomiting",
    "chronic nausea", "constant nausea", "waves of nausea", "morning sickness",
    "missed period negative test", "late period", "early period", "spotting",
    "bleeding between periods", "prolonged periods", "heavy bleeding",
    "light periods", "painful ovulation", "ovarian pain", "pelvic pressure",
    "pelvic discomfort", "pelvic fullness", "uterine pain", "cervical pain",
    "vaginal itching", "vaginal burning", "vaginal discharge", "abnormal discharge",
    "painful intercourse", "pain during sex", "deep dyspareunia", "superficial dyspareunia",
    "testicular pain", "scrotal pain", "penile pain", "groin discomfort",
    "low sperm count", "male infertility", "ejaculatory pain", "premature ejaculation",
    "delayed ejaculation", "retrograde ejaculation", "painful ejaculation",
    "urinary urgency", "urinary frequency", "nocturia", "bedwetting",
    "urine leakage", "stress incontinence", "urge incontinence", "overflow incontinence",
    "weak urine stream", "split urine stream", "difficulty starting urine",
    "straining to urinate", "incomplete emptying", "urinary hesitancy",
    "frothy urine", "bubbly urine", "dark yellow urine", "orange urine",
    "red urine", "brown urine", "tea colored urine", "pink urine",
    "pale stool", "clay colored stool", "black stool", "tarry stool",
    "red stool", "bloody stool", "mucus in stool", "undigested food in stool",
    "floating stool", "foul smelling stool", "oily stool", "steatorrhea",
    "small stool", "thin stool", "pencil thin stool", "ribbon like stool",
    "hard stool", "lumpy stool", "constipation alternating with diarrhea",
    "urgent bowel movement", "incomplete evacuation", "tenesmus",
    "anal pain", "rectal pain", "anal itching", "pruritus ani",
    "rectal bleeding", "bright red blood", "dark blood", "occult blood",
    "sweating at night", "night sweats drenching", "cold sweats", "hot flashes at night",
    "fever chills", "low grade fever", "recurrent fever", "unexplained fever",
    "high fever", "intermittent fever", "evening fever", "morning fever",
    "rigors", "shaking chills", "cold hands and feet", "clammy skin",
    "dry skin patches", "scaly skin", "flaky skin", "peeling skin",
    "skin discoloration", "hyperpigmentation", "hypopigmentation", "red skin",
    "purple skin", "blue skin", "yellow skin", "orange skin",
    "skin sensitivity", "skin burning", "skin stinging", "skin tingling",
    "skin numbness", "skin pain", "skin tenderness", "allodynia",
    "hyperalgesia", "hypoesthesia", "paresthesia", "dysesthesia",
    "formication", "crawling sensation", "bugs crawling on skin",
    "internal vibrations", "body buzzing", "internal shaking", "internal trembling",
]

# Body locations for location-specific queries
BODY_LOCATIONS = [
    "left side", "right side", "both sides", "upper body", "lower body",
    "left arm", "right arm", "left leg", "right leg", "both legs",
    "left hand", "right hand", "left foot", "right foot", "both feet",
    "upper back", "lower back", "middle back", "neck", "shoulders",
    "upper abdomen", "lower abdomen", "pelvis", "groin", "hips",
    "knees", "ankles", "wrists", "elbows", "fingers", "toes",
    "scalp", "forehead", "temples", "face", "eyes", "ears", "jaw",
    "throat", "under ribs", "between shoulder blades", "chest",
    "left shoulder", "right shoulder", "left hip", "right hip",
    "left knee", "right knee", "left ankle", "right ankle",
    "left wrist", "right wrist", "left elbow", "right elbow",
    "left breast", "right breast", "under left breast", "under right breast",
    "behind left eye", "behind right eye", "behind left ear", "behind right ear",
    "top of head", "back of head", "side of head", "front of head",
    "left side of chest", "right side of chest", "center of chest",
    "left side of abdomen", "right side of abdomen", "upper left abdomen",
    "upper right abdomen", "lower left abdomen", "lower right abdomen",
    "left flank", "right flank", "left buttock", "right buttock",
    "tailbone", "sacrum", "coccyx", "spine", "spinal cord",
    "left testicle", "right testicle", "penis", "vagina", "vulva",
    "anus", "rectum", "perineum", "bladder", "uterus", "ovaries",
    "left ovary", "right ovary", "left lung", "right lung",
    "left kidney", "right kidney", "liver", "gallbladder", "pancreas",
    "spleen", "appendix", "stomach", "intestines", "colon",
]

# Time modifiers
TIME_MODIFIERS = [
    "at night", "in morning", "in the morning", "in evening", "in the evening",
    "late at night", "early morning", "late morning", "afternoon", "midnight",
    "around mealtime", "before breakfast", "after breakfast", "after lunch",
    "after dinner", "before bed", "upon awakening", "upon standing", "upon sitting",
    "while eating", "while drinking", "during meals", "between meals",
    "during sleep", "after waking", "after nap", "when sleeping",
    "waking up", "going to sleep", "first thing in morning", "before sleep",
    "middle of night", "early hours", "late afternoon", "early evening",
    "pre dawn", "post midnight", "every morning", "every night", "every evening",
    "all day", "all night", "throughout day", "throughout night",
    "24 7", "constantly", "continuously", "intermittently", "periodically",
]

# Age and demographic modifiers
AGE_MODIFIERS = [
    "in toddlers", "in infants", "in babies", "in newborns",
    "in children", "in kids", "in teenagers", "in adolescents",
    "in young adults", "in adults", "in middle aged", "in elderly",
    "in seniors", "in older adults", "in women under 30", "in women over 40",
    "in women over 50", "in women over 60", "in men under 30", "in men over 40",
    "in men over 50", "in men over 60", "in pregnant women", "in nursing mothers",
    "in breastfeeding moms", "in postmenopausal women", "in menopausal women",
    "in perimenopausal women", "in puberty", "in menopause", "in pregnancy",
    "first trimester", "second trimester", "third trimester", "postpartum",
    "during pregnancy", "after pregnancy", "before pregnancy", "after childbirth",
    "in young children", "in school age children", "in preschoolers",
]

# Duration and frequency modifiers
DURATION_MODIFIERS = [
    "lasting one day", "lasting a few days", "lasting a week", "lasting two weeks",
    "lasting a month", "lasting 3 months", "lasting 6 months", "lasting a year",
    "for a long time", "for a short time", "temporarily", "permanently",
    "off and on", "on and off", "every few days", "every few weeks",
    "every few months", "once a week", "twice a week", "three times a week",
    "several times a day", "multiple times a day", "constant", "continuous",
    "for 3 days", "for a week", "for 2 weeks", "for a month", "for years",
    "chronic", "acute", "recurring", "recurrent", "persistent", "intermittent",
    "occasional", "frequent", "constant", "episodic", "cyclical", "periodic",
]

# Severity modifiers
SEVERITY_MODIFIERS = [
    "mild", "moderate", "severe", "extreme", "intense", "unbearable",
    "debilitating", "disabling", "incapacitating", "excruciating",
    "mild to moderate", "moderate to severe", "mild to severe",
    "mild occasional", "mild frequent", "severe occasional", "severe frequent",
    "moderate constant", "severe constant", "mild constant",
    "mild intermittent", "moderate intermittent", "severe intermittent",
    "getting worse", "getting better", "improving", "worsening", "progressive",
    "stable", "fluctuating", "variable", "unpredictable", "consistent",
]

# Activity modifiers
ACTIVITY_MODIFIERS = [
    "after running", "after walking", "after swimming", "after lifting",
    "after climbing stairs", "during exercise", "during physical activity",
    "during workout", "when active", "at rest", "while resting",
    "with movement", "without movement", "when moving", "when bending",
    "when coughing", "when sneezing", "when breathing", "when swallowing",
    "when chewing", "when talking", "when laughing", "when crying",
    "during work", "at work", "after work", "during sleep", "during sex",
    "after sex", "during exercise", "post workout", "pre workout",
    "when standing up", "when sitting down", "when lying down",
    "when getting up", "when turning head", "when looking up", "when looking down",
]

# Food and drink modifiers
FOOD_DRINK_MODIFIERS = [
    "after eating", "after drinking", "after eating sweets", "after eating spicy food",
    "after eating fatty food", "after eating fruits", "after eating vegetables",
    "after drinking water", "after drinking alcohol", "after drinking caffeine",
    "after drinking milk", "after coffee", "after tea", "after soda",
    "when hungry", "when full", "on full stomach", "on empty stomach",
    "before eating", "before drinking", "during meals", "after meals",
    "after dairy", "after gluten", "after sugar", "after carbs",
    "after red meat", "after seafood", "after nuts", "after eggs",
    "after breakfast", "after lunch", "after dinner", "after snacking",
]

# Weather and environment modifiers
WEATHER_MODIFIERS = [
    "in cold weather", "in hot weather", "in humid weather", "in dry weather",
    "when raining", "barometric pressure", "altitude", "high altitude",
    "low altitude", "air conditioning", "heating", "in winter", "in summer",
    "in spring", "in fall", "seasonal", "in allergy season", "during allergies",
    "in damp weather", "in windy weather", "in sunny weather", "in cloudy weather",
    "temperature changes", "weather changes", "climate sensitivity",
]

# Position and movement modifiers
POSITION_MODIFIERS = [
    "when sleeping", "during sleep", "upon waking", "after nap",
    "lying on back", "lying on stomach", "lying on left side", "lying on right side",
    "sitting up", "standing up", "bending over", "leaning forward",
    "leaning backward", "turning over", "getting out of bed", "getting into bed",
    "when reclining", "when prone", "when supine", "on side",
    "elevated position", "flat position", "head elevated", "legs elevated",
]

# Stress and emotion modifiers
STRESS_EMOTION_MODIFIERS = [
    "when stressed", "from stress", "due to stress", "during anxiety",
    "anxiety induced", "stress induced", "when nervous", "when worried",
    "emotional trigger", "panic attack", "when anxious", "when depressed",
    "when angry", "when sad", "when happy", "when excited",
    "emotional stress", "physical stress", "mental stress", "work stress",
    "relationship stress", "financial stress", "during panic", "after panic attack",
]

# Question patterns
QUESTION_PATTERNS = [
    "what causes {symptom}",
    "what are causes of {symptom}",
    "common causes of {symptom}",
    "most common causes of {symptom}",
    "leading causes of {symptom}",
    "main causes of {symptom}",
    "possible causes of {symptom}",
    "potential causes of {symptom}",
    "likely causes of {symptom}",
    "triggers for {symptom}",
    "what triggers {symptom}",
    "risk factors for {symptom}",
    "how to treat {symptom}",
    "how to cure {symptom}",
    "how to relieve {symptom}",
    "how to stop {symptom}",
    "how to fix {symptom}",
    "how to manage {symptom}",
    "how to prevent {symptom}",
    "best treatment for {symptom}",
    "most effective treatment for {symptom}",
    "natural remedies for {symptom}",
    "home remedies for {symptom}",
    "herbal remedies for {symptom}",
    "treatment options for {symptom}",
    "when to worry about {symptom}",
    "when to see a doctor for {symptom}",
    "when to go to er for {symptom}",
    "when is {symptom} an emergency",
    "when is {symptom} serious",
    "is {symptom} serious",
    "is {symptom} normal",
    "is {symptom} dangerous",
    "is {symptom} common",
    "should i worry about {symptom}",
    "should i be concerned about {symptom}",
    "what does {symptom} mean",
    "what is {symptom} a sign of",
    "what is {symptom} indicating",
    "can {symptom} be serious",
    "why do i have {symptom}",
    "why am i having {symptom}",
    "why am i experiencing {symptom}",
    "why do i keep getting {symptom}",
    "what helps {symptom}",
    "what makes {symptom} worse",
    "what makes {symptom} better",
    "what relieves {symptom}",
    "what aggravates {symptom}",
    "how long does {symptom} last",
    "how common is {symptom}",
    "diseases that cause {symptom}",
    "conditions that cause {symptom}",
    "illnesses that cause {symptom}",
    "disorders that cause {symptom}",
    "medical conditions that cause {symptom}",
    "health conditions causing {symptom}",
    "illnesses with {symptom}",
    "what doctor to see for {symptom}",
    "what specialist for {symptom}",
    "doctor for {symptom}",
    "specialist for {symptom}",
    "tests for {symptom}",
    "diagnosis for {symptom}",
    "{symptom} diagnosis",
    "{symptom} tests",
    "{symptom} workup",
    "{symptom} evaluation",
    "{symptom} assessment",
    "{symptom} screening",
    "immediate relief for {symptom}",
    "quick relief for {symptom}",
    "fast relief for {symptom}",
    "instant relief for {symptom}",
    "suffering from {symptom}",
    "experiencing {symptom}",
    "dealing with {symptom}",
    "struggling with {symptom}",
    "battling {symptom}",
    "coping with {symptom}",
    "living with {symptom}",
]

# Disease-specific question patterns
DISEASE_QUESTION_PATTERNS = [
    "what are symptoms of {disease}",
    "what are signs of {disease}",
    "what causes {disease}",
    "early signs of {disease}",
    "early symptoms of {disease}",
    "warning signs of {disease}",
    "first signs of {disease}",
    "initial symptoms of {disease}",
    "how is {disease} diagnosed",
    "how is {disease} treated",
    "is {disease} curable",
    "is {disease} serious",
    "is {disease} contagious",
    "is {disease} hereditary",
    "is {disease} autoimmune",
    "is {disease} life threatening",
    "can {disease} be prevented",
    "can {disease} be cured",
    "can {disease} go away",
    "can {disease} come back",
    "does {disease} go away",
    "does {disease} affect life expectancy",
    "what happens if {disease} is untreated",
    "what triggers {disease}",
    "what worsens {disease}",
    "what improves {disease}",
    "how common is {disease}",
    "who gets {disease}",
    "{disease} symptoms",
    "{disease} signs",
    "{disease} causes",
    "{disease} treatment",
    "{disease} diagnosis",
    "{disease} prognosis",
    "{disease} complications",
    "{disease} prevention",
    "{disease} risk factors",
    "{disease} in women",
    "{disease} in men",
    "{disease} in children",
    "{disease} in adults",
    "{disease} in elderly",
    "{disease} and pregnancy",
    "{disease} diet",
    "{disease} exercise",
    "{disease} lifestyle",
    "{disease} management",
    "{disease} medications",
    "{disease} surgery",
    "{disease} natural treatment",
    "{disease} home remedies",
    "{disease} alternative treatment",
    "{disease} holistic treatment",
    "living with {disease}",
    "coping with {disease}",
    "{disease} support",
    "{disease} help",
    "{disease} resources",
    "{disease} awareness",
    "{disease} facts",
    "{disease} statistics",
    "{disease} research",
    "{disease} clinical trials",
    "{disease} new treatments",
    "{disease} breakthrough",
    "acute {disease}",
    "chronic {disease}",
    "early stage {disease}",
    "late stage {disease}",
    "advanced {disease}",
    "mild {disease}",
    "severe {disease}",
    "signs you have {disease}",
    "how to know if you have {disease}",
    "how to tell if you have {disease}",
    "testing for {disease}",
    "tests for {disease}",
    "diagnosis of {disease}",
    "diagnosing {disease}",
    "screening for {disease}",
    "early detection of {disease}",
    "catching {disease} early",
    "{disease} testing",
    "{disease} screening",
    "{disease} workup",
    "workup for {disease}",
    "evaluation for {disease}",
    "assessment for {disease}",
    "checking for {disease}",
    "examination for {disease}",
    "{disease} onset symptoms",
    "{disease} initial symptoms",
    "{disease} first signs",
    "{disease} progression",
    "{disease} stages",
    "{disease} advanced symptoms",
    "{disease} late stage symptoms",
    "{disease} end stage symptoms",
    "{disease} mild symptoms",
    "{disease} moderate symptoms",
    "{disease} severe symptoms",
    "{disease} flare up symptoms",
    "{disease} acute attack",
    "{disease} chronic symptoms",
    "how to prevent {disease}",
    "ways to prevent {disease}",
    "preventing {disease}",
    "avoiding {disease}",
    "reducing risk of {disease}",
    "lowering risk of {disease}",
    "diet for {disease}",
    "foods for {disease}",
    "foods to avoid with {disease}",
    "foods to eat with {disease}",
    "exercise for {disease}",
    "exercises for {disease}",
    "lifestyle changes for {disease}",
    "tips for living with {disease}",
    "coping with {disease}",
    "managing {disease} naturally",
    "{disease} self care",
    "{disease} home care",
    "{disease} recovery time",
    "{disease} healing time",
    "{disease} outlook",
    "{disease} survival rate",
    "{disease} life expectancy",
    "{disease} long term effects",
    "{disease} permanent damage",
    "{disease} curable or not",
    "living with {disease} daily",
    "{disease} daily life",
    "{disease} quality of life",
    "{disease} support groups",
    "{disease} patient stories",
    "{disease} success stories",
    "{disease} recovery stories",
    "{disease} treatment success rate",
    "{disease} vs similar conditions",
    "conditions similar to {disease}",
    "conditions mistaken for {disease}",
    "diseases that mimic {disease}",
    "{disease} misdiagnosis",
    "{disease} differential diagnosis",
]

# Disease-symptom relationship patterns
DISEASE_SYMPTOM_PATTERNS = [
    "can {disease} cause {symptom}",
    "does {disease} cause {symptom}",
    "why does {disease} cause {symptom}",
    "is {symptom} a symptom of {disease}",
    "is {symptom} a sign of {disease}",
    "{disease} causing {symptom}",
    "{symptom} from {disease}",
    "{symptom} due to {disease}",
    "{symptom} caused by {disease}",
    "{symptom} associated with {disease}",
    "{symptom} related to {disease}",
    "{symptom} linked to {disease}",
    "connection between {disease} and {symptom}",
    "relationship between {disease} and {symptom}",
    "{disease} and {symptom} connection",
    "can {disease} cause weight gain",
    "can {disease} cause weight loss",
    "can {disease} cause fatigue",
    "can {disease} cause hair loss",
    "can {disease} cause anxiety",
    "can {disease} cause depression",
    "can {disease} cause headaches",
    "can {disease} cause dizziness",
    "can {disease} cause nausea",
    "can {disease} cause chest pain",
    "can {disease} cause shortness of breath",
    "can {disease} cause abdominal pain",
    "can {disease} cause back pain",
    "can {disease} cause joint pain",
    "can {disease} cause muscle pain",
    "can {disease} cause insomnia",
    "can {disease} cause skin problems",
    "can {disease} cause vision problems",
    "can {disease} cause hearing problems",
    "can {disease} cause memory problems",
    "can {disease} affect pregnancy",
    "can {disease} affect fertility",
]

# Symptom combination patterns
SYMPTOM_COMBO_PATTERNS = [
    "{symptom1} and {symptom2}",
    "{symptom1} along with {symptom2}",
    "{symptom1} accompanied by {symptom2}",
    "{symptom1} together with {symptom2}",
    "{symptom1} combined with {symptom2}",
    "{symptom1} plus {symptom2}",
    "simultaneous {symptom1} and {symptom2}",
    "{symptom1} and {symptom2} at same time",
    "{symptom1} and {symptom2} together",
    "{symptom1} then {symptom2}",
    "{symptom2} after {symptom1}",
    "{symptom1} followed by {symptom2}",
    "alternating {symptom1} and {symptom2}",
    "{symptom1} without {symptom2}",
    "{symptom1} but no {symptom2}",
]

# Symptom description patterns
SYMPTOM_DESCRIPTION_PATTERNS = [
    "throbbing {symptom}",
    "sharp {symptom}",
    "stabbing {symptom}",
    "dull {symptom}",
    "burning {symptom}",
    "aching {symptom}",
    "shooting {symptom}",
    "radiating {symptom}",
    "spreading {symptom}",
    "localized {symptom}",
    "generalized {symptom}",
    "diffuse {symptom}",
    "widespread {symptom}",
    "cramping {symptom}",
    "pressure {symptom}",
    "tightness {symptom}",
    "heaviness {symptom}",
    "pulling {symptom}",
]

# Emergency and urgency patterns
EMERGENCY_PATTERNS = [
    "when is {symptom} an emergency",
    "when is {symptom} serious",
    "{symptom} emergency room",
    "{symptom} urgent care",
    "should i go to er for {symptom}",
    "should i go to urgent care for {symptom}",
    "red flag {symptom}",
    "warning signs with {symptom}",
    "{symptom} red flags",
    "dangerous {symptom}",
    "{symptom} emergency symptoms",
    "life threatening {symptom}",
]

# Cause and trigger patterns
CAUSE_PATTERNS = [
    "can stress cause {symptom}",
    "can anxiety cause {symptom}",
    "can dehydration cause {symptom}",
    "can medication cause {symptom}",
    "can lack of sleep cause {symptom}",
    "can poor diet cause {symptom}",
    "can exercise cause {symptom}",
    "can weather cause {symptom}",
    "can allergies cause {symptom}",
    "can infection cause {symptom}",
    "medication causing {symptom}",
    "drugs causing {symptom}",
    "{symptom} from medication",
    "{symptom} side effect",
    "{symptom} as side effect",
    "drug induced {symptom}",
    "medication induced {symptom}",
]

# More pattern variations
ADDITIONAL_PATTERNS = [
    "new {symptom}",
    "new onset {symptom}",
    "sudden onset {symptom}",
    "gradual onset {symptom}",
    "worsening {symptom}",
    "progressive {symptom}",
    "improving {symptom}",
    "resolving {symptom}",
    "recurring {symptom}",
    "returning {symptom}",
    "{symptom} no other symptoms",
    "{symptom} without other symptoms",
    "{symptom} isolated",
    "{symptom} alone",
    "{symptom} on one side",
    "{symptom} on both sides",
    "left sided {symptom}",
    "right sided {symptom}",
    "{symptom} left side only",
    "{symptom} right side only",
    "{symptom} with fever",
    "{symptom} without fever",
    "{symptom} with chills",
    "{symptom} no fever",
    "{symptom} with pain",
    "{symptom} without pain",
    "{symptom} with rash",
    "{symptom} with swelling",
    "unilateral {symptom}",
    "bilateral {symptom}",
    "waking up with {symptom}",
    "going to sleep with {symptom}",
    "morning {symptom}",
    "nighttime {symptom}",
    "waking with {symptom}",
    "waking up with {symptom}",
    "{symptom} worse after eating",
    "{symptom} worse at night",
    "{symptom} worse in morning",
    "{symptom} better after eating",
    "{symptom} better with rest",
    "{symptom} better when lying down",
    "{symptom} radiating to arm",
    "{symptom} radiating to leg",
    "{symptom} radiating to back",
    "{symptom} radiating to jaw",
    "{symptom} during work",
    "{symptom} at work",
    "{symptom} after work",
    "{symptom} during sleep",
]


def slugify(text: str) -> str:
    """Convert text to URL-friendly slug format"""
    return text.lower().replace(" ", "-").replace("/", "-")


def generate_slugs() -> Set[str]:
    """Generate 1 million unique SEO-friendly health slugs"""
    slugs = set()
    diseases = list(DISEASE_SYMPTOM_MAP.keys())
    symptoms = COMMON_SYMPTOMS
    
    print("Starting slug generation...")
    print(f"Diseases: {len(diseases)}, Symptoms: {len(symptoms)}")
    
    # ========================================================================
    # PATTERN 1: Disease-Symptom relationships (~150,000 slugs)
    # ========================================================================
    print("\n[1/20] Generating disease-symptom relationships...")
    for disease in diseases:
        disease_slug = slugify(disease)
        disease_symptoms = DISEASE_SYMPTOM_MAP[disease]
        
        for symptom in disease_symptoms:
            symptom_slug = slugify(symptom)
            
            # Core patterns
            patterns = [
                f"can-{disease_slug}-cause-{symptom_slug}",
                f"does-{disease_slug}-cause-{symptom_slug}",
                f"why-does-{disease_slug}-cause-{symptom_slug}",
                f"is-{symptom_slug}-a-symptom-of-{disease_slug}",
                f"is-{symptom_slug}-a-sign-of-{disease_slug}",
                f"{disease_slug}-causing-{symptom_slug}",
                f"{symptom_slug}-from-{disease_slug}",
                f"{symptom_slug}-due-to-{disease_slug}",
                f"{symptom_slug}-caused-by-{disease_slug}",
                f"{symptom_slug}-associated-with-{disease_slug}",
                f"{symptom_slug}-related-to-{disease_slug}",
                f"{symptom_slug}-linked-to-{disease_slug}",
            ]
            
            for p in patterns:
                slugs.add(p)
    
    print(f"  After disease-symptom patterns: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 2: Disease-specific questions (~100,000 slugs)
    # ========================================================================
    print("\n[2/20] Generating disease-specific questions...")
    for disease in diseases:
        disease_slug = slugify(disease)
        
        for pattern in DISEASE_QUESTION_PATTERNS[:50]:
            slug = pattern.format(disease=disease_slug)
            slugs.add(slugify(slug))
    
    print(f"  After disease questions: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 3: Symptom questions (~100,000 slugs)
    # ========================================================================
    print("\n[3/20] Generating symptom questions...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for pattern in QUESTION_PATTERNS[:30]:
            slug = pattern.format(symptom=symptom_slug)
            slugs.add(slugify(slug))
    
    print(f"  After symptom questions: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 4: Time-based variations (~50,000 slugs)
    # ========================================================================
    print("\n[4/20] Generating time-based variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for time_mod in TIME_MODIFIERS:
            time_slug = slugify(time_mod)
            slugs.add(f"{symptom_slug}-{time_slug}")
    
    print(f"  After time variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 5: Age-specific variations (~50,000 slugs)
    # ========================================================================
    print("\n[5/20] Generating age-specific variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for age_mod in AGE_MODIFIERS:
            age_slug = slugify(age_mod)
            slugs.add(f"{symptom_slug}-{age_slug}")
    
    print(f"  After age variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 6: Duration and frequency (~40,000 slugs)
    # ========================================================================
    print("\n[6/20] Generating duration/frequency variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for dur_mod in DURATION_MODIFIERS:
            dur_slug = slugify(dur_mod)
            slugs.add(f"{symptom_slug}-{dur_slug}")
    
    print(f"  After duration variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 7: Severity variations (~40,000 slugs)
    # ========================================================================
    print("\n[7/20] Generating severity variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for sev_mod in SEVERITY_MODIFIERS:
            sev_slug = slugify(sev_mod)
            slugs.add(f"{sev_slug}-{symptom_slug}")
    
    print(f"  After severity variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 8: Body location variations (~100,000 slugs)
    # ========================================================================
    print("\n[8/20] Generating body location variations...")
    for symptom in symptoms[:200]:  # Top 200 symptoms
        symptom_slug = slugify(symptom)
        
        for location in BODY_LOCATIONS:
            loc_slug = slugify(location)
            slugs.add(f"{symptom_slug}-in-{loc_slug}")
            slugs.add(f"{symptom_slug}-on-{loc_slug}")
    
    print(f"  After body location variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 9: Activity-related (~50,000 slugs)
    # ========================================================================
    print("\n[9/20] Generating activity-related variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for act_mod in ACTIVITY_MODIFIERS[:20]:
            act_slug = slugify(act_mod)
            slugs.add(f"{symptom_slug}-{act_slug}")
    
    print(f"  After activity variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 10: Food and drink related (~40,000 slugs)
    # ========================================================================
    print("\n[10/20] Generating food/drink variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for food_mod in FOOD_DRINK_MODIFIERS[:20]:
            food_slug = slugify(food_mod)
            slugs.add(f"{symptom_slug}-{food_slug}")
    
    print(f"  After food variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 11: Weather variations (~30,000 slugs)
    # ========================================================================
    print("\n[11/20] Generating weather variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for weather_mod in WEATHER_MODIFIERS:
            weather_slug = slugify(weather_mod)
            slugs.add(f"{symptom_slug}-{weather_slug}")
    
    print(f"  After weather variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 12: Position variations (~30,000 slugs)
    # ========================================================================
    print("\n[12/20] Generating position variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for pos_mod in POSITION_MODIFIERS:
            pos_slug = slugify(pos_mod)
            slugs.add(f"{symptom_slug}-{pos_slug}")
    
    print(f"  After position variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 13: Stress and emotion (~30,000 slugs)
    # ========================================================================
    print("\n[13/20] Generating stress/emotion variations...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for stress_mod in STRESS_EMOTION_MODIFIERS:
            stress_slug = slugify(stress_mod)
            slugs.add(f"{symptom_slug}-{stress_slug}")
    
    print(f"  After stress variations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 14: Symptom descriptions (~30,000 slugs)
    # ========================================================================
    print("\n[14/20] Generating symptom descriptions...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for desc_pattern in SYMPTOM_DESCRIPTION_PATTERNS[:10]:
            slug = desc_pattern.format(symptom=symptom_slug)
            slugs.add(slugify(slug))
    
    print(f"  After symptom descriptions: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 15: Emergency patterns (~20,000 slugs)
    # ========================================================================
    print("\n[15/20] Generating emergency patterns...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for emerg_pattern in EMERGENCY_PATTERNS:
            slug = emerg_pattern.format(symptom=symptom_slug)
            slugs.add(slugify(slug))
    
    print(f"  After emergency patterns: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 16: Cause patterns (~20,000 slugs)
    # ========================================================================
    print("\n[16/20] Generating cause patterns...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for cause_pattern in CAUSE_PATTERNS:
            slug = cause_pattern.format(symptom=symptom_slug)
            slugs.add(slugify(slug))
    
    print(f"  After cause patterns: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 17: Symptom combinations (~50,000 slugs)
    # ========================================================================
    print("\n[17/20] Generating symptom combinations...")
    # Create pairs of common symptoms
    common_symptom_pairs = [
        ("fatigue", "headache"), ("nausea", "dizziness"), ("chest pain", "shortness of breath"),
        ("fever", "chills"), ("abdominal pain", "nausea"), ("back pain", "leg pain"),
        ("joint pain", "muscle pain"), ("anxiety", "depression"), ("insomnia", "fatigue"),
        ("cough", "congestion"), ("diarrhea", "nausea"), ("constipation", "bloating"),
        ("weight loss", "fatigue"), ("hair loss", "fatigue"), ("dizziness", "nausea"),
        ("headache", "nausea"), ("chest pain", "dizziness"), ("swelling", "pain"),
        ("numbness", "tingling"), ("fever", "headache"), ("cough", "fever"),
        ("rash", "itching"), ("vomiting", "diarrhea"), ("weakness", "fatigue"),
        ("palpitations", "anxiety"), ("confusion", "dizziness"), ("blurred vision", "headache"),
        ("sore throat", "fever"), ("ear pain", "headache"), ("joint pain", "stiffness"),
        ("muscle pain", "weakness"), ("stomach pain", "bloating"), ("chest tightness", "cough"),
    ]
    
    for s1, s2 in common_symptom_pairs:
        s1_slug = slugify(s1)
        s2_slug = slugify(s2)
        
        for combo_pattern in SYMPTOM_COMBO_PATTERNS:
            slug = combo_pattern.format(symptom1=s1_slug, symptom2=s2_slug)
            slugs.add(slugify(slug))
    
    print(f"  After symptom combinations: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 18: Additional patterns (~50,000 slugs)
    # ========================================================================
    print("\n[18/20] Generating additional patterns...")
    for symptom in symptoms:
        symptom_slug = slugify(symptom)
        
        for add_pattern in ADDITIONAL_PATTERNS[:25]:
            slug = add_pattern.format(symptom=symptom_slug)
            slugs.add(slugify(slug))
    
    print(f"  After additional patterns: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 19: Disease symptoms with modifiers (~50,000 slugs)
    # ========================================================================
    print("\n[19/20] Generating disease symptoms with modifiers...")
    modifiers = [
        "in females", "in males", "in women", "in men", "in children",
        "in adults", "in elderly", "at night", "in morning", "after eating",
        "during pregnancy", "before period", "during period", "after period",
        "suddenly", "gradually", "chronic", "intermittent", "constant",
        "severe", "mild", "moderate", "sharp", "dull", "burning",
    ]
    
    for disease in diseases:
        disease_slug = slugify(disease)
        disease_symptoms = DISEASE_SYMPTOM_MAP[disease]
        
        for symptom in disease_symptoms[:5]:  # Top 5 symptoms per disease
            symptom_slug = slugify(symptom)
            
            for mod in modifiers[:15]:
                mod_slug = slugify(mod)
                slugs.add(f"{disease_slug}-{symptom_slug}-{mod_slug}")
    
    print(f"  After disease symptom modifiers: {len(slugs):,}")
    
    # ========================================================================
    # PATTERN 20: Pain-specific patterns (~40,000 slugs)
    # ========================================================================
    print("\n[20/20] Generating pain-specific patterns...")
    pain_types = ["pain", "discomfort", "ache", "soreness", "tenderness"]
    body_parts = [
        "head", "chest", "abdomen", "back", "neck", "shoulder", "arm", "leg",
        "hip", "knee", "foot", "hand", "wrist", "elbow", "ankle", "jaw",
        "ear", "eye", "throat", "stomach", "side", "flank", "groin", "pelvis",
        "breast", "testicle", "scalp", "face", "rib", "buttock", "heel",
        "lower back", "upper back", "middle back", "left side", "right side",
    ]
    
    pain_descriptors = [
        "sharp", "dull", "throbbing", "burning", "stabbing", "aching",
        "cramping", "shooting", "radiating", "constant", "intermittent",
        "severe", "mild", "moderate", "chronic", "acute",
    ]
    
    for pain in pain_types:
        pain_slug = slugify(pain)
        
        for body_part in body_parts:
            bp_slug = slugify(body_part)
            slugs.add(f"{bp_slug}-{pain_slug}")
            slugs.add(f"{pain_slug}-in-{bp_slug}")
            slugs.add(f"{bp_slug}-{pain_slug}-causes")
            slugs.add(f"{bp_slug}-{pain_slug}-treatment")
            slugs.add(f"{bp_slug}-{pain_slug}-relief")
            slugs.add(f"{bp_slug}-{pain_slug}-at-night")
            slugs.add(f"{bp_slug}-{pain_slug}-in-morning")
            slugs.add(f"{bp_slug}-{pain_slug}-after-eating")
            slugs.add(f"{bp_slug}-{pain_slug}-left-side")
            slugs.add(f"{bp_slug}-{pain_slug}-right-side")
            
            for desc in pain_descriptors:
                desc_slug = slugify(desc)
                slugs.add(f"{desc_slug}-{bp_slug}-{pain_slug}")
    
    print(f"  After pain patterns: {len(slugs):,}")
    
    # ========================================================================
    # ADDITIONAL PATTERNS TO REACH 1 MILLION
    # ========================================================================
    
    # Generate more variations if needed
    while len(slugs) < 1_000_000:
        print(f"\n[Additional] Current count: {len(slugs):,}, generating more...")
        
        # More disease variations
        for disease in diseases:
            d = slugify(disease)
            symptoms_list = DISEASE_SYMPTOM_MAP[disease]
            
            for symptom in symptoms_list:
                s = slugify(symptom)
                
                # More time combinations
                for time_mod in TIME_MODIFIERS:
                    t = slugify(time_mod)
                    slugs.add(f"{d}-causing-{s}-{t}")
                    slugs.add(f"{s}-from-{d}-{t}")
                
                # More age combinations
                for age_mod in AGE_MODIFIERS:
                    a = slugify(age_mod)
                    slugs.add(f"{s}-from-{d}-{a}")
        
        # More symptom variations
        for symptom in symptoms:
            s = slugify(symptom)
            
            # More combinations
            for loc in BODY_LOCATIONS:
                l = slugify(loc)
                slugs.add(f"{s}-affecting-{l}")
                slugs.add(f"{s}-radiating-to-{l}")
            
            for act in ACTIVITY_MODIFIERS:
                a = slugify(act)
                slugs.add(f"{s}-when-{a}")
            
            for time in TIME_MODIFIERS:
                t = slugify(time)
                slugs.add(f"{s}-that-worsens-{t}")
                slugs.add(f"{s}-that-improves-{t}")
        
        # More cross-pattern combinations
        for disease in diseases[:50]:
            d = slugify(disease)
            
            for symptom in symptoms[:100]:
                s = slugify(symptom)
                
                for time in TIME_MODIFIERS[:10]:
                    t = slugify(time)
                    slugs.add(f"can-{d}-cause-{s}-{t}")
                
                for age in AGE_MODIFIERS[:10]:
                    a = slugify(age)
                    slugs.add(f"can-{d}-cause-{s}-{a}")
        
        if len(slugs) >= 1_000_000:
            break
        
        # Even more variations
        for s1 in symptoms[:50]:
            s1_slug = slugify(s1)
            
            for s2 in symptoms[:50]:
                if s1 != s2:
                    s2_slug = slugify(s2)
                    slugs.add(f"{s1_slug}-or-{s2_slug}")
                    slugs.add(f"difference-between-{s1_slug}-and-{s2_slug}")
        
        if len(slugs) >= 1_000_000:
            break
        
        # Treatment patterns
        treatments = [
            "treatment", "cure", "remedy", "relief", "medicine", "medication",
            "home remedy", "natural remedy", "herbal remedy", "alternative treatment",
            "holistic treatment", "best treatment", "natural cure", "home cure",
        ]
        
        for symptom in symptoms:
            s = slugify(symptom)
            
            for treatment in treatments:
                t = slugify(treatment)
                slugs.add(f"{t}-for-{s}")
        
        if len(slugs) >= 1_000_000:
            break
        
        # Doctor and specialist patterns
        specialists = [
            "doctor", "specialist", "physician", "expert", "clinic",
            "hospital", "center", "institute", "practice", "provider",
        ]
        
        for symptom in symptoms:
            s = slugify(symptom)
            
            for specialist in specialists:
                sp = slugify(specialist)
                slugs.add(f"{sp}-for-{s}")
                slugs.add(f"best-{sp}-for-{s}")
                slugs.add(f"{s}-{sp}")
        
        if len(slugs) >= 1_000_000:
            break
        
        # Duration patterns
        durations = [
            "for 1 day", "for 2 days", "for 3 days", "for a week",
            "for 2 weeks", "for a month", "for 3 months", "for 6 months",
            "for a year", "chronic", "acute", "recurring",
        ]
        
        for symptom in symptoms:
            s = slugify(symptom)
            
            for duration in durations:
                d = slugify(duration)
                slugs.add(f"{s}-{d}")
                slugs.add(f"having-{s}-{d}")
        
        if len(slugs) >= 1_000_000:
            break
        
        # More body part symptom combinations
        for body_part in BODY_LOCATIONS:
            bp = slugify(body_part)
            
            for symptom in symptoms[:100]:
                s = slugify(symptom)
                slugs.add(f"{bp}-{s}")
                slugs.add(f"{s}-{bp}-area")
                slugs.add(f"{s}-around-{bp}")
        
        if len(slugs) >= 1_000_000:
            break
        
        # Even more combinations
        for disease in diseases:
            d = slugify(disease)
            
            for time in TIME_MODIFIERS[:15]:
                t = slugify(time)
                slugs.add(f"{d}-symptoms-{t}")
                slugs.add(f"{d}-worse-{t}")
                slugs.add(f"{d}-better-{t}")
        
        if len(slugs) >= 1_000_000:
            break
        
        # Final push
        for symptom in symptoms:
            s = slugify(symptom)
            slugs.add(f"why-{s}-happens")
            slugs.add(f"reason-behind-{s}")
            slugs.add(f"what-really-causes-{s}")
            slugs.add(f"understanding-{s}")
            slugs.add(f"explaining-{s}")
            slugs.add(f"the-truth-about-{s}")
            slugs.add(f"everything-about-{s}")
            slugs.add(f"all-about-{s}")
            slugs.add(f"guide-to-{s}")
            slugs.add(f"complete-guide-to-{s}")
        
        break  # Exit after one more iteration
    
    return slugs


def main():
    """Main function to generate and save slugs"""
    print("=" * 70)
    print("HEALTH SEO SLUG GENERATOR - 1 MILLION SLUGS")
    print("=" * 70)
    
    start_time = time.time()
    
    # Generate slugs
    slugs = generate_slugs()
    
    # Convert to sorted list
    slugs_list = sorted(list(slugs))
    
    # Trim to exactly 1 million
    if len(slugs_list) > 1_000_000:
        slugs_list = slugs_list[:1_000_000]
    
    # Convert to JSON format
    output = [{"slug": slug} for slug in slugs_list]
    
    # Save to file
    output_path = "slug.json"
    print(f"\nSaving {len(output):,} slugs to {output_path}...")
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2)
    
    # Statistics
    elapsed_time = time.time() - start_time
    
    print("\n" + "=" * 70)
    print("GENERATION COMPLETE!")
    print("=" * 70)
    print(f"Total unique slugs: {len(output):,}")
    print(f"Time elapsed: {elapsed_time:.2f} seconds")
    print(f"Output file: {output_path}")
    print("=" * 70)
    
    # Print sample slugs
    print("\n--- Sample Slugs ---")
    print("First 20:")
    for item in output[:20]:
        print(f"  {item['slug']}")
    
    print("\nMiddle 20 (500,000-500,020):")
    for item in output[500000:500020]:
        print(f"  {item['slug']}")
    
    print("\nLast 20:")
    for item in output[-20:]:
        print(f"  {item['slug']}")


if __name__ == "__main__":
    main()
